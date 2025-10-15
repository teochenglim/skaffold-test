# build & push via BuildKit in default ns
buildctl --addr "$BUILDKIT_ADDR" build \
  --frontend dockerfile.v0 \
  --local context=. --local dockerfile=. \
  --output type=image,name=${IMAGE}:${DEV_TAG},push=true \
  --import-cache type=registry,ref=${CACHE_REF} \
  --export-cache type=registry,mode=max,ref=${CACHE_REF}

# force pull new image by restarting pods (namespace: default)
kubectl -n default rollout restart deploy/${APP}
kubectl -n default rollout status deploy/${APP}
