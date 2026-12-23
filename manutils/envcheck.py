"""Tells a student whether the running server fits the notebook.

Usage in the first cell of a notebook:
    import sys; sys.path.insert(0, '/home/jovyan/__MANUAL/manutils')
    from envcheck import check; check('db1')

Keys: any, ds, spark, db1, db2, airflow, hadoop, r, cpp, ai, dsh; add '+proxy' for notebooks
that open web apps through jupyter-server-proxy, e.g. 'ds+proxy'.
Never raises: prints a verdict only.
"""
import importlib.util
import os
import shutil
import socket

PROFILES = {
    'ds': 'Data Science environment with AI agent',
    'spark': 'Spark environment with AI agent',
    'db1': 'Databases environment #1: PostgreSQL, SQLite',
    'db2': 'Databases environment #2: MongoDB, ClickHouse',
    'airflow': 'Airflow environment',
    'hadoop': 'Hadoop (with YARN) and Spark environment',
    'r': 'R environment',
    'cpp': 'C++ environment',
    'ai': 'Data Science environment with AI agent',
    'dsh': 'Data Science environment with DeepSeek Harness',
}


def _module(name):
    return importlib.util.find_spec(name) is not None


def _resolves(host):
    try:
        socket.gethostbyname(host)
        return True
    except OSError:
        return False


PROBES = {
    'ds': lambda: _module('sklearn') and _module('pandas'),
    'spark': lambda: _module('pyspark'),
    'db1': lambda: bool(os.environ.get('POSTGRESQL_USER')) and _resolves('miba-postgres-demo'),
    'db2': lambda: bool(shutil.which('mongod')) and bool(shutil.which('clickhouse')),
    'airflow': lambda: bool(shutil.which('airflow')),
    'hadoop': lambda: bool(shutil.which('hdfs')),
    'r': lambda: bool(shutil.which('R')),
    'cpp': lambda: bool(shutil.which('xcpp')),
    'ai': lambda: bool(shutil.which('opencode')) and bool(os.environ.get('LITELLM_API_KEY')),
    'dsh': lambda: bool(shutil.which('dsh')) and bool(os.environ.get('LITELLM_API_KEY')),
}


def check(key):
    base, _, extra = key.partition('+')
    problems = []
    if base != 'any' and not PROBES[base]():
        problems.append(f'this notebook needs the profile "{PROFILES[base]}". '
                        'Stop your server (File -> Hub Control Panel -> Stop My Server) and start it with that profile.')
    if extra == 'proxy':
        for var in ('JUPYTERHUB_HOST_NAME', 'JUPYTERHUB_SERVICE_PREFIX'):
            if not os.environ.get(var):
                problems.append(f'environment variable {var} is not set, links to web apps will be wrong.')
    if problems:
        print('CHECK FAILED / ПРОВЕРКА НЕ ПРОЙДЕНА')
        for p in problems:
            print(' -', p)
    else:
        print('OK: the environment fits this notebook / окружение подходит')
