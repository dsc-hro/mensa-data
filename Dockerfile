# Start from Jupyter's minimal notebook (has Python + conda/mamba + JupyterLab)
FROM jupyter/minimal-notebook:latest

# Switch to root for installs
USER root

# Copy requirements early for better layer caching
COPY requirements.txt /tmp/requirements.txt

# Install JupyterHub + your Python requirements into the same environment as the notebook server
RUN pip install --no-cache-dir jupyterhub \
    && if [ -s /tmp/requirements.txt ]; then pip install --no-cache-dir -r /tmp/requirements.txt; fi

# Add a lightweight JupyterHub config (SimpleSpawner + DummyAuthenticator for local use)
COPY jupyterhub_config.py /etc/jupyterhub/jupyterhub_config.py
RUN chown -R ${NB_UID}:${NB_GID} /etc/jupyterhub

# Back to the notebook user
USER ${NB_UID}
