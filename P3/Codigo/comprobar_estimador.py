"""Comprobaciones mínimas de un árbol de decisión propio como estimador de scikit-learn (Práctica 3).

Código proporcionado por el curso. No lo modifiquéis. Uso:

    from comprobar_estimador import comprobar_estimador
    comprobar_estimador(MiArbolClasificador(...), X, y)

``X`` es la matriz **numérica** que recibe vuestro modelo (ya preprocesada) e ``y`` la variable
objetivo. Para ir rápido se usan como mucho 800 patrones.

No sustituye a ``sklearn.utils.estimator_checks.check_estimator``, que podéis investigar; aquí se
comprueba lo que pide el enunciado.
"""
from __future__ import annotations

import ast
import inspect
import textwrap

import numpy as np
from sklearn.base import (BaseEstimator, ClassifierMixin, RegressorMixin, clone, is_classifier,
                          is_regressor)
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

__all__ = ["comprobar_estimador"]

# Lo que el árbol propio no puede usar: los árboles de scikit-learn y los ensembles del Tema 8.
_PROHIBIDAS = ("DecisionTreeClassifier", "DecisionTreeRegressor", "ExtraTreeClassifier",
               "ExtraTreeRegressor", "BaseDecisionTree", "RandomForestClassifier",
               "RandomForestRegressor", "ExtraTreesClassifier", "ExtraTreesRegressor",
               "GradientBoostingClassifier", "GradientBoostingRegressor",
               "HistGradientBoostingClassifier", "HistGradientBoostingRegressor",
               "AdaBoostClassifier", "AdaBoostRegressor", "BaggingClassifier", "BaggingRegressor",
               "IsolationForest", "VotingClassifier", "VotingRegressor", "StackingClassifier",
               "StackingRegressor")


def _objetos(valor, profundidad=0):
    """Recorre los atributos aprendidos (listas, diccionarios, tuplas) y devuelve los objetos."""
    if profundidad > 3:
        return
    yield valor
    if isinstance(valor, dict):
        for v in valor.values():
            yield from _objetos(v, profundidad + 1)
    elif isinstance(valor, (list, tuple)):
        for v in valor[:2000]:
            yield from _objetos(v, profundidad + 1)


def _iguales(a, b) -> bool:
    """Igualdad de dos arrays en la que NaN es igual a NaN (p. ej., los umbrales de las hojas)."""
    try:
        return bool(np.array_equal(a, b, equal_nan=True))
    except TypeError:
        return bool(np.array_equal(a, b))


def _usos_prohibidos(clase):
    """Nombres prohibidos que el código de la clase (y de sus clases madre propias) usa de verdad.

    Se analiza el código con ``ast``: los comentarios y los textos de documentación no cuentan."""
    usados, fuentes = set(), []
    for c in clase.__mro__:
        if c.__module__.split(".")[0] in ("sklearn", "builtins", "abc"):
            continue
        # Se lee el código de cada método: en un cuaderno, inspect no encuentra el de la clase
        # entera, pero sí el de sus funciones.
        for valor in vars(c).values():
            f = getattr(valor, "__func__", valor)
            f = getattr(f, "fget", f)
            if inspect.isfunction(f):
                try:
                    fuentes.append(textwrap.dedent(inspect.getsource(f)))
                except (OSError, TypeError):
                    return None
    if not fuentes:
        return None
    for fuente in fuentes:
        try:
            arbol = ast.parse(fuente)
        except SyntaxError:
            return None
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Name):
                usados.add(nodo.id)
            elif isinstance(nodo, ast.Attribute):
                usados.add(nodo.attr)
            elif isinstance(nodo, (ast.Import, ast.ImportFrom)):
                modulo = getattr(nodo, "module", None) or ""
                if modulo.startswith("sklearn.tree") or modulo.startswith("sklearn.ensemble"):
                    usados.add(modulo)
                for alias in nodo.names:
                    usados.add(alias.name.split(".")[-1])
                    if alias.name.startswith(("sklearn.tree", "sklearn.ensemble")):
                        usados.add(alias.name)
    return sorted(n for n in usados if n in _PROHIBIDAS or n.startswith(("sklearn.tree", "sklearn.ensemble")))


def comprobar_estimador(est, X, y, max_patrones: int = 800) -> bool:
    """Imprime una lista de comprobaciones y devuelve True si todas se cumplen."""
    res: list[tuple[str, str]] = []           # (estado, texto); estado en {"OK", "FALLA", "INFO"}

    def ok(texto: str, cond: bool) -> None:
        res.append(("OK" if cond else "FALLA", texto))

    def info(texto: str) -> None:
        res.append(("INFO", texto))

    X = np.asarray(X, dtype=float)
    y = np.asarray(y)
    if len(X) > max_patrones:
        idx = np.random.default_rng(0).choice(len(X), size=max_patrones, replace=False)
        X, y = X[np.sort(idx)], y[np.sort(idx)]
    clasif = is_classifier(est)
    regr = is_regressor(est)
    mixin = ClassifierMixin if clasif else RegressorMixin
    nombre_mixin = mixin.__name__

    # 1. Herencia
    mro = type(est).__mro__
    ok("es un clasificador o un regresor de scikit-learn", clasif or regr)
    ok("hereda de BaseEstimator", isinstance(est, BaseEstimator))
    if clasif or regr:
        ok(f"hereda de {nombre_mixin} y de BaseEstimator, en ese orden",
           mixin in mro and BaseEstimator in mro and mro.index(mixin) < mro.index(BaseEstimator))
    heredadas = [c.__name__ for c in mro if c.__name__ in _PROHIBIDAS]
    ok("no hereda de ningún árbol ni ensemble de scikit-learn", not heredadas)

    # 2. __init__ sin lógica y parámetros
    params = est.get_params(deep=False)
    firma = [p for p in inspect.signature(type(est).__init__).parameters if p != "self"]
    ok("__init__ guarda cada parámetro con su mismo nombre", set(params) == set(firma))
    ok("__init__ no crea atributos aparte de los parámetros",
       set(k for k in vars(est) if not k.startswith("__")) <= set(params))
    ok("clone() conserva los parámetros", clone(est).get_params(deep=False) == params)

    # 3. fit y predict
    e1 = clone(est)
    antes = set(vars(e1))
    devuelto = e1.fit(X, y)
    ok("fit devuelve el propio estimador", devuelto is e1)
    nuevos = [a for a in set(vars(e1)) - antes if a.endswith("_") and not a.startswith("__")]
    ok("fit guarda lo aprendido en atributos terminados en guion bajo", len(nuevos) > 0)
    dentro = sorted({type(o).__name__ for a in nuevos for o in _objetos(getattr(e1, a))
                     if type(o).__name__ in _PROHIBIDAS})
    ok("lo aprendido no contiene árboles ni ensembles de scikit-learn"
       + (f" (contiene: {', '.join(dentro)})" if dentro else ""), not dentro)
    usadas = _usos_prohibidos(type(est))
    if usadas is None:
        info("no se ha podido leer el código de la clase para revisarlo")
    else:
        ok("el código de la clase no usa árboles ni ensembles de scikit-learn"
           + (f" (aparece: {', '.join(usadas)})" if usadas else ""), not usadas)
    pred = np.asarray(e1.predict(X))
    ok("predict devuelve una predicción por patrón", pred.shape == (len(X),))
    if clasif:
        ok("tiene classes_ y predice solo clases de classes_",
           hasattr(e1, "classes_") and np.isin(pred, e1.classes_).all())
    else:
        ok("predice números finitos", np.issubdtype(pred.dtype, np.number) and np.isfinite(pred).all())
    ok("dos ajustes con los mismos parámetros dan las mismas predicciones",
       np.array_equal(np.asarray(clone(est).fit(X, y).predict(X)), pred))
    antes_pred = dict(vars(e1))
    copias = {a: v.copy() for a, v in antes_pred.items() if isinstance(v, np.ndarray)}
    e1.predict(X)
    despues = vars(e1)
    ok("predict no modifica el estimador",
       set(despues) == set(antes_pred) and all(despues[a] is antes_pred[a] for a in antes_pred)
       and all(_iguales(despues[a], c) for a, c in copias.items()))

    # 4. Integración con scikit-learn
    cv = StratifiedKFold(3, shuffle=True, random_state=0) if clasif else KFold(3, shuffle=True, random_state=0)
    try:
        punt = cross_val_score(Pipeline([("escalado", StandardScaler()), ("modelo", clone(est))]), X, y, cv=cv)
        ok("funciona dentro de un Pipeline y con cross_val_score", np.isfinite(punt).all())
    except Exception as err:                       # noqa: BLE001
        ok(f"funciona dentro de un Pipeline y con cross_val_score ({type(err).__name__}: {err})", False)

    # 5. Información: ¿en qué se diferencia del árbol de scikit-learn con sus valores por defecto?
    try:
        base = (DecisionTreeClassifier if clasif else DecisionTreeRegressor)(random_state=0).fit(X, y)
        pb = base.predict(X)
        nombre = "DecisionTreeClassifier()" if clasif else "DecisionTreeRegressor()"
        if clasif:
            info(f"coincide con {nombre} en el {100 * np.mean(pb == pred):.1f} % de las "
                 "predicciones sobre estos mismos patrones de entrenamiento")
        else:
            info(f"diferencia media con {nombre}: {np.mean(np.abs(pb - pred)):.4g} sobre estos "
                 "mismos patrones de entrenamiento")
    except Exception:                              # noqa: BLE001
        info("no se ha podido comparar con el árbol de scikit-learn")

    for estado, texto in res:
        print(f"  [{estado}] {texto}")
    todo = all(e != "FALLA" for e, _ in res)
    print("TODO CORRECTO" if todo else "HAY COMPROBACIONES QUE FALLAN")
    return todo
