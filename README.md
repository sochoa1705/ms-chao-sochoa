# ms-chao-sochoa

Microservicio interno que responde con el texto `chao` a `GET /chao`. En OpenShift, ms-hola lo consulta a través del Service `ms-chao-sochoa` en el puerto 8000. El endpoint `GET /live` devuelve `ok`.

## Prueba local con Python

Desde la raíz de este repositorio, ejecuta en PowerShell con Python 3 instalado.

```powershell
python -m unittest -v
$env:PORT = '8001'
python main.py
```

En otra terminal, verifica que la primera petición devuelve `chao` y la segunda devuelve `ok`.

```powershell
curl.exe -fsS http://127.0.0.1:8001/chao
curl.exe -fsS http://127.0.0.1:8001/live
```

## Publicación y despliegue

Cada push a `main` activa [el workflow de CI/CD](.github/workflows/ci-cd.yml). El job `build` ejecuta las pruebas y publica la imagen en Docker Hub con el SHA del commit como etiqueta. Después prepara los manifiestos con el digest de esa imagen. El job `deploy` descarga los manifiestos de la misma ejecución, comprueba que el commit siga en la punta de `main`, aplica los recursos en OpenShift y espera el rollout.

Configura `DOCKERHUB_USERNAME` como variable y `DOCKERHUB_PAT` como secreto de GitHub Actions. Si publicas en una organización, indica su nombre en `DOCKERHUB_NAMESPACE`. Para OpenShift, configura `OPENSHIFT_SERVER` y `OPENSHIFT_NAMESPACE` como variables o secretos, y `OPENSHIFT_TOKEN` como secreto. El proyecto del laboratorio es `saomgp0517-dev`.
