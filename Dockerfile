FROM odoo:16.0

# Installer dépendances python supplémentaires
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt || true

# Copie des addons custom
COPY ./addons /mnt/extra-addons

# Expositon du port Odoo
EXPOSE 8069
