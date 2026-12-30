
from base import *

CONTROLS = [
 ('IAM-01','Politique','action_glob','Action trop large','Énumérer les actions nécessaires','Élevé'),
 ('IAM-02','Politique','resource_glob','Périmètre des ressources trop large','Limiter les ARN autorisés','Élevé'),
 ('IAM-03','Utilisateur IAM','mfa_off','MFA désactivée','Activer MFA','Élevé'),
 ('IAM-04','Rôle IAM','trust_open','Relation de confiance ouverte','Restreindre les principaux et ajouter des conditions','Élevé'),
 ('NET-01','Security Group','ssh_world','SSH accessible depuis Internet','Restreindre les sources ou utiliser Session Manager','Élevé'),
 ('NET-02','Security Group','rdp_world','RDP accessible depuis Internet','Restreindre les sources','Élevé'),
 ('EC2-01','EC2','public_ip','Adresse publique attribuée','Retirer l’adresse publique si inutile','Moyen'),
 ('EC2-02','EC2','imdsv1','IMDSv1 autorisé','Exiger les jetons IMDSv2','Élevé'),
 ('S3-01','S3','public_access','Blocage d’accès public incomplet','Activer les quatre options de blocage','Élevé'),
 ('S3-02','S3','no_versioning','Versionnage désactivé','Activer le versionnage','Moyen'),
]

def inventory(hardened=False):
    issues = not hardened
    return {
        'vpc-demo': ('VPC', {}, []),
        'subnet-app': ('Sous-réseau', {}, ['vpc-demo']),
        'sg-app': ('Security Group', {'ssh_world': issues, 'rdp_world': issues}, ['vpc-demo']),
        'vm-app': ('EC2', {'public_ip': issues, 'imdsv1': issues}, ['subnet-app', 'sg-app', 'role-app']),
        'bucket-demo': ('S3', {'public_access': issues, 'no_versioning': issues}, []),
        'user-demo': ('Utilisateur IAM', {'mfa_off': issues}, ['policy-demo']),
        'role-app': ('Rôle IAM', {'trust_open': issues}, ['policy-demo']),
        'policy-demo': ('Politique', {'action_glob': issues, 'resource_glob': issues}, ['bucket-demo']),
    }

def audit(resources):
    return [dict(control=code, resource=resource, severity=severity, finding=label, remediation=fix)
            for resource, (kind, config, _) in resources.items()
            for code, target, key, label, fix, severity in CONTROLS
            if target == kind and config.get(key) is True]

def view(path, params, post):
    if post or path not in ('/', '/export.json', '/export.csv'):
        return 404, 'text/plain', 'Route introuvable.'
    mode = params.get('mode', 'before')
    if mode not in ('before', 'after'):
        raise ValueError()
    resources = inventory(mode == 'after')
    results = audit(resources)
    if path.startswith('/export'):
        return (200, *export(results, path.split('.')[-1]))
    graph = ''.join(f"""<details><summary>{escape(key)} · {escape(kind)}</summary>
<p>Relations sortantes · {escape(', '.join(links) or 'Aucune')}</p></details>""" for key, (kind, _, links) in resources.items())
    return 200, 'text/html', page('Cloud Security Cosmographer', 'Inventaire AWS synthétique · Audit en lecture seule', f"""
<nav><a href="/?mode=before">Avant durcissement</a><a href="/?mode=after">Après durcissement</a>
<a href="/export.csv?mode={mode}">CSV</a><a href="/export.json?mode={mode}">JSON</a></nav>
<section><h2>{len(results)} constats · {'Après' if mode == 'after' else 'Avant'}</h2>
<p>Comparaison du jeu fourni · {len(audit(inventory()))} avant / {len(audit(inventory(True)))} après.</p>
{table(['Contrôle','Ressource','Sévérité','Constat','Correction'],[r.values() for r in results]) if results else '<p>Aucun constat pour les dix contrôles du laboratoire.</p>'}</section>
<section><h2>Carte des relations</h2>{graph}</section>
<section><h2>Inventaire</h2>{table(['Identifiant','Type','Relations'],[(k,v[0],', '.join(v[2])) for k,v in resources.items()])}</section>""")

route(view, 8103)

