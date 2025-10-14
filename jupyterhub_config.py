# --- Basic, local-only JupyterHub config using DummyAuthenticator + SimpleSpawner ---

c = get_config()  # noqa

# Auth: accept any username/password (local dev only!)
c.JupyterHub.authenticator_class = 'dummy'
c.Authenticator.admin_users = {'admin'}  # log in as "admin" to be admin

# Spawn notebook servers in the same container/process space
from jupyterhub.spawner import SimpleLocalProcessSpawner
c.JupyterHub.spawner_class = SimpleLocalProcessSpawner

# Start users directly in JupyterLab
c.Spawner.default_url = '/lab'

# Set the working directory to the mounted volume
# Your host project directory (.) is mounted to /home/jovyan/work by docker-compose
c.Spawner.notebook_dir = '/home/jovyan/work'

# Keep it on the default Hub port
c.JupyterHub.bind_url = 'http://:8000'
