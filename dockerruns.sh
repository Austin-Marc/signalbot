docker run --hostname=1af537a3524a 
--env=MODE=native 
--env=PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
 --env=GIN_MODE=release --env=PORT=8080 --env=BUILD_VERSION=0.93 
 --env=SIGNAL_CLI_REST_API_PLUGIN_SHARED_OBJ_DIR=/usr/bin/ 
 --env=LANG=en_US.UTF-8 --env=SIGNAL_CLI_CONFIG_DIR=/home/.local/share/signal-cli 
 --env=SIGNAL_CLI_UID=1000 --env=SIGNAL_CLI_GID=1000 
 --volume=C:\config\signal-api:/home/.local/share/signal-cli 
 --network=bridge -p 8081:8080 
 --restart=always --label='io.buildah.version=1.33.7' 
 --label='org.opencontainers.image.ref.name=ubuntu' --label='org.opencontainers.image.version=22.04' 
 --runtime=runc -d bbernhard/signal-cli-rest-api


docker run --hostname=3392c536b9a8 
--env=MODE=json-rpc 
--env=PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin 
--env=GIN_MODE=release --env=PORT=8080 --env=BUILD_VERSION=0.93 --env=SIGNAL_CLI_REST_API_PLUGIN_SHARED_OBJ_DIR=/usr/bin/ --env=LANG=en_US.UTF-8 --env=SIGNAL_CLI_CONFIG_DIR=/home/.local/share/signal-cli --env=SIGNAL_CLI_UID=1000 --env=SIGNAL_CLI_GID=1000 --volume=C:\config\signal-api:/home/.local/share/signal-cli --network=local-network-test -p 8080:8080 --restart=always --label='io.buildah.version=1.33.7' --label='org.opencontainers.image.ref.name=ubuntu' --label='org.opencontainers.image.version=22.04' --runtime=runc -d bbernhard/signal-cli-rest-api

docker run -d --name signal-api --restart=always -p 8080:8080 --volume=C:\config\signal-api:/home/.local/share/signal-cli -e 'MODE=native' bbernhard/signal-cli-rest-api
docker run  -d --env-file .env --network=local-network-test --name=aibot signalbot



docker build --no-cache -t signalbot .