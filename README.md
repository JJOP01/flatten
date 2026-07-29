# flatten #

tool for flattening repo into one file, easy for LLM reading but also piecing together context quickly

# deployment #

````bash
cd flatten/
py -m pip install -e .
```
- adds "flatten" executable to PATH

# usage #

```bash
flatten project
flatten restore project.flat
```