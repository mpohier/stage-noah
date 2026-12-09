# Exercice 12 : configurer et créer le cluster Kind

## Objectif

Créer un cluster Kubernetes local dont un port NodePort est accessible depuis la machine hôte.

## Consignes

Créer un fichier `kind/kind-config.yaml` avec :

- une configuration Kind valide ;
- un nœud de type `control-plane` ;
- le label `ingress-ready=true` sur ce nœud ;
- un port exposé depuis l'hôte `8080` vers le port `30080` du nœud.

Exemple de structure attendue :

```yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
    kubeadmConfigPatches:
      - |
        kind: InitConfiguration
        nodeRegistration:
          kubeletExtraArgs:
            node-labels: "ingress-ready=true"
    extraPortMappings:
      - containerPort: 30080
        hostPort: 8080
        protocol: TCP
```

Créer le cluster avec cette configuration :

```bash
kind create cluster --name dev-stage-noah --config kind/kind-config.yaml
```

## Critères de réussite

```bash
kubectl cluster-info
kubectl get nodes
kubectl get node dev-stage-noah-control-plane \
  -o jsonpath='{.metadata.labels.ingress-ready}'
docker port dev-stage-noah-control-plane 8080/tcp
```

Le nœud doit être `Ready`, son label doit être `true` et Docker doit montrer que le port local `8080` est publié.

[Exercice précédent](11-deployment.md) · [Retour au parcours](README.md) · [Exercice suivant](13-image-kind.md)
