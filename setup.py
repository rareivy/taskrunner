from setuptools import setup, find_packages

setup(
    name='taskrunner',
    version='1.0.0',
    description='Simple in-process task queue with retries and error handling',
    author='rareivy',
    license='MIT',
    packages=find_packages(),
    python_requires='>=3.7',
)
