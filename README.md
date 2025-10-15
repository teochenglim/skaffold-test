1. install dependancy

```
brew install buildkit skaffold

```


2. test on skaffold


```bash
chenglim.teo@Mac:~/code/htx/skaffold-test$ skaffold dev
Generating tags...
 - teochenglim/streamlit-starter -> teochenglim/streamlit-starter:dev-chenglim.teo
Checking cache...
 - teochenglim/streamlit-starter: Not found. Building
Starting build...
Building [teochenglim/streamlit-starter]...
Target platforms: [linux/arm64]
#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 417B done
#1 DONE 0.0s

#2 resolve image config for docker-image://docker.io/docker/dockerfile:1.7
#2 ...

#3 [auth] docker/dockerfile:pull token for registry-1.docker.io
#3 DONE 0.0s

#2 resolve image config for docker-image://docker.io/docker/dockerfile:1.7
#2 DONE 3.3s

#4 docker-image://docker.io/docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e
#4 resolve docker.io/docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e 0.0s done
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 0B / 11.24MB 0.2s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 1.05MB / 11.24MB 0.6s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 2.10MB / 11.24MB 0.8s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 3.15MB / 11.24MB 0.9s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 4.19MB / 11.24MB 1.1s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 5.24MB / 11.24MB 1.2s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 6.29MB / 11.24MB 1.4s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 7.34MB / 11.24MB 1.5s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 8.39MB / 11.24MB 1.8s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 10.49MB / 11.24MB 2.0s
#4 sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 11.24MB / 11.24MB 2.0s done
#4 extracting sha256:6e230fe0035dc5b9d8d5e65513d1f11ae3b25d14362031fb540a4c23bf862933 0.1s done
#4 DONE 2.2s

#5 [internal] load metadata for docker.io/library/python:3.11-slim
#5 ...

#6 [auth] library/python:pull token for registry-1.docker.io
#6 DONE 0.0s

#5 [internal] load metadata for docker.io/library/python:3.11-slim
#5 DONE 2.3s

#7 [internal] load .dockerignore
#7 transferring context: 2B done
#7 DONE 0.0s

#8 [internal] load build context
#8 DONE 0.0s

#9 [stage-0 1/6] FROM docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0
#9 resolve docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0 done
#9 DONE 0.0s

#10 importing cache manifest from docker.io/teochenglim/streamlit-starter-cache:latest
#10 ...

#11 [auth] teochenglim/streamlit-starter-cache:pull token for registry-1.docker.io
#11 DONE 0.0s

#10 importing cache manifest from docker.io/teochenglim/streamlit-starter-cache:latest
#10 ERROR: failed to configure registry cache importer: docker.io/teochenglim/streamlit-starter-cache:latest: not found

#8 [internal] load build context
#8 transferring context: 4.97kB 0.0s done
#8 DONE 0.1s

#9 [stage-0 1/6] FROM docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 0B / 14.31MB 0.2s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 0B / 30.14MB 0.2s
#9 sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 0B / 4.60MB 0.2s
#9 sha256:e150ba8b67217c79dd90fc1f6a43e4a1c3dc62841e8393d16b4defca3afc81d3 0B / 249B 0.2s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 1.05MB / 14.31MB 0.9s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 2.10MB / 14.31MB 1.2s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 3.15MB / 14.31MB 1.7s
#9 sha256:e150ba8b67217c79dd90fc1f6a43e4a1c3dc62841e8393d16b4defca3afc81d3 249B / 249B 1.5s done
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 4.19MB / 14.31MB 2.1s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 2.10MB / 30.14MB 2.0s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 5.24MB / 14.31MB 2.7s
#9 sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 1.05MB / 4.60MB 2.7s
#9 sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 2.10MB / 4.60MB 3.2s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 6.29MB / 14.31MB 3.5s
#9 sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 3.15MB / 4.60MB 3.6s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 4.19MB / 30.14MB 3.8s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 7.34MB / 14.31MB 4.1s
#9 sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 4.60MB / 4.60MB 3.9s done
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 8.39MB / 14.31MB 4.4s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 9.44MB / 14.31MB 4.5s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 6.29MB / 30.14MB 4.5s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 10.49MB / 14.31MB 5.0s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 11.53MB / 14.31MB 5.3s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 8.39MB / 30.14MB 5.3s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 12.58MB / 14.31MB 5.6s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 13.63MB / 14.31MB 5.7s
#9 sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 14.31MB / 14.31MB 5.8s done
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 10.49MB / 30.14MB 5.9s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 13.63MB / 30.14MB 6.2s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 15.73MB / 30.14MB 6.6s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 17.83MB / 30.14MB 6.9s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 19.92MB / 30.14MB 7.2s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 22.02MB / 30.14MB 7.5s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 24.12MB / 30.14MB 7.8s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 26.21MB / 30.14MB 8.1s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 29.36MB / 30.14MB 8.4s
#9 sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 30.14MB / 30.14MB 8.5s done
#9 extracting sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412
#9 extracting sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 0.6s done
#9 DONE 9.2s

#9 [stage-0 1/6] FROM docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0
#9 extracting sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 0.1s done
#9 DONE 9.3s

#9 [stage-0 1/6] FROM docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0
#9 extracting sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7
#9 extracting sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 0.3s done
#9 DONE 9.6s

#9 [stage-0 1/6] FROM docker.io/library/python:3.11-slim@sha256:ff8533f48e12b705fc20d339fde2ec61d0b234dd9366bab3bc84d7b70a45c8c0
#9 extracting sha256:e150ba8b67217c79dd90fc1f6a43e4a1c3dc62841e8393d16b4defca3afc81d3 done
#9 DONE 9.6s

#12 [stage-0 2/6] WORKDIR /app
#12 DONE 0.2s

#13 [stage-0 3/6] COPY requirements.txt ./
#13 DONE 0.0s

#14 [stage-0 4/6] COPY src/ ./
#14 DONE 0.0s

#15 [stage-0 5/6] RUN --mount=type=cache,target=/root/.cache/pip     pip install -r requirements.txt
#15 1.076 Collecting streamlit (from -r requirements.txt (line 1))
#15 1.250   Downloading streamlit-1.50.0-py3-none-any.whl.metadata (9.5 kB)
#15 1.342 Collecting altair!=5.4.0,!=5.4.1,<6,>=4.0 (from streamlit->-r requirements.txt (line 1))
#15 1.390   Downloading altair-5.5.0-py3-none-any.whl.metadata (11 kB)
#15 1.468 Collecting blinker<2,>=1.5.0 (from streamlit->-r requirements.txt (line 1))
#15 1.517   Downloading blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
#15 1.585 Collecting cachetools<7,>=4.0 (from streamlit->-r requirements.txt (line 1))
#15 1.626   Downloading cachetools-6.2.1-py3-none-any.whl.metadata (5.5 kB)
#15 1.722 Collecting click<9,>=7.0 (from streamlit->-r requirements.txt (line 1))
#15 1.770   Downloading click-8.3.0-py3-none-any.whl.metadata (2.6 kB)
#15 2.108 Collecting numpy<3,>=1.23 (from streamlit->-r requirements.txt (line 1))
#15 2.161   Downloading numpy-2.3.3-cp311-cp311-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl.metadata (62 kB)
#15 2.221      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 62.1/62.1 kB 892.1 kB/s eta 0:00:00
#15 2.311 Collecting packaging<26,>=20 (from streamlit->-r requirements.txt (line 1))
#15 2.361   Downloading packaging-25.0-py3-none-any.whl.metadata (3.3 kB)
#15 2.530 Collecting pandas<3,>=1.4.0 (from streamlit->-r requirements.txt (line 1))
#15 2.595   Downloading pandas-2.3.3-cp311-cp311-manylinux_2_24_aarch64.manylinux_2_28_aarch64.whl.metadata (91 kB)
#15 2.597      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 91.2/91.2 kB 305.2 MB/s eta 0:00:00
#15 2.789 Collecting pillow<12,>=7.1.0 (from streamlit->-r requirements.txt (line 1))
#15 2.835   Downloading pillow-11.3.0-cp311-cp311-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl.metadata (9.0 kB)
#15 2.995 Collecting protobuf<7,>=3.20 (from streamlit->-r requirements.txt (line 1))
#15 3.047   Downloading protobuf-6.32.1-cp39-abi3-manylinux2014_aarch64.whl.metadata (593 bytes)
#15 3.172 Collecting pyarrow>=7.0 (from streamlit->-r requirements.txt (line 1))
#15 3.217   Downloading pyarrow-21.0.0-cp311-cp311-manylinux_2_28_aarch64.whl.metadata (3.3 kB)
#15 3.300 Collecting requests<3,>=2.27 (from streamlit->-r requirements.txt (line 1))
#15 3.345   Downloading requests-2.32.5-py3-none-any.whl.metadata (4.9 kB)
#15 3.407 Collecting tenacity<10,>=8.1.0 (from streamlit->-r requirements.txt (line 1))
#15 3.447   Downloading tenacity-9.1.2-py3-none-any.whl.metadata (1.2 kB)
#15 3.500 Collecting toml<2,>=0.10.1 (from streamlit->-r requirements.txt (line 1))
#15 3.559   Downloading toml-0.10.2-py2.py3-none-any.whl.metadata (7.1 kB)
#15 3.614 Collecting typing-extensions<5,>=4.4.0 (from streamlit->-r requirements.txt (line 1))
#15 3.659   Downloading typing_extensions-4.15.0-py3-none-any.whl.metadata (3.3 kB)
#15 3.818 Collecting watchdog<7,>=2.1.5 (from streamlit->-r requirements.txt (line 1))
#15 3.864   Downloading watchdog-6.0.0-py3-none-manylinux2014_aarch64.whl.metadata (44 kB)
#15 3.873      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 44.3/44.3 kB 4.5 MB/s eta 0:00:00
#15 3.944 Collecting gitpython!=3.1.19,<4,>=3.0.7 (from streamlit->-r requirements.txt (line 1))
#15 3.988   Downloading gitpython-3.1.45-py3-none-any.whl.metadata (13 kB)
#15 4.065 Collecting pydeck<1,>=0.8.0b4 (from streamlit->-r requirements.txt (line 1))
#15 4.116   Downloading pydeck-0.9.1-py2.py3-none-any.whl.metadata (4.1 kB)
#15 4.210 Collecting tornado!=6.5.0,<7,>=6.0.3 (from streamlit->-r requirements.txt (line 1))
#15 4.260   Downloading tornado-6.5.2-cp39-abi3-manylinux_2_17_aarch64.manylinux2014_aarch64.whl.metadata (2.8 kB)
#15 4.335 Collecting jinja2 (from altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 4.384   Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
#15 4.453 Collecting jsonschema>=3.0 (from altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 4.495   Downloading jsonschema-4.25.1-py3-none-any.whl.metadata (7.6 kB)
#15 4.595 Collecting narwhals>=1.14.2 (from altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 4.639   Downloading narwhals-2.8.0-py3-none-any.whl.metadata (11 kB)
#15 4.706 Collecting gitdb<5,>=4.0.1 (from gitpython!=3.1.19,<4,>=3.0.7->streamlit->-r requirements.txt (line 1))
#15 4.758   Downloading gitdb-4.0.12-py3-none-any.whl.metadata (1.2 kB)
#15 4.851 Collecting python-dateutil>=2.8.2 (from pandas<3,>=1.4.0->streamlit->-r requirements.txt (line 1))
#15 4.898   Downloading python_dateutil-2.9.0.post0-py2.py3-none-any.whl.metadata (8.4 kB)
#15 4.974 Collecting pytz>=2020.1 (from pandas<3,>=1.4.0->streamlit->-r requirements.txt (line 1))
#15 5.023   Downloading pytz-2025.2-py2.py3-none-any.whl.metadata (22 kB)
#15 5.074 Collecting tzdata>=2022.7 (from pandas<3,>=1.4.0->streamlit->-r requirements.txt (line 1))
#15 5.123   Downloading tzdata-2025.2-py2.py3-none-any.whl.metadata (1.4 kB)
#15 5.307 Collecting charset_normalizer<4,>=2 (from requests<3,>=2.27->streamlit->-r requirements.txt (line 1))
#15 5.355   Downloading charset_normalizer-3.4.4-cp311-cp311-manylinux2014_aarch64.manylinux_2_17_aarch64.manylinux_2_28_aarch64.whl.metadata (37 kB)
#15 5.413 Collecting idna<4,>=2.5 (from requests<3,>=2.27->streamlit->-r requirements.txt (line 1))
#15 5.459   Downloading idna-3.11-py3-none-any.whl.metadata (8.4 kB)
#15 5.530 Collecting urllib3<3,>=1.21.1 (from requests<3,>=2.27->streamlit->-r requirements.txt (line 1))
#15 5.585   Downloading urllib3-2.5.0-py3-none-any.whl.metadata (6.5 kB)
#15 5.646 Collecting certifi>=2017.4.17 (from requests<3,>=2.27->streamlit->-r requirements.txt (line 1))
#15 5.702   Downloading certifi-2025.10.5-py3-none-any.whl.metadata (2.5 kB)
#15 5.770 Collecting smmap<6,>=3.0.1 (from gitdb<5,>=4.0.1->gitpython!=3.1.19,<4,>=3.0.7->streamlit->-r requirements.txt (line 1))
#15 5.852   Downloading smmap-5.0.2-py3-none-any.whl.metadata (4.3 kB)
#15 5.946 Collecting MarkupSafe>=2.0 (from jinja2->altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 5.991   Downloading markupsafe-3.0.3-cp311-cp311-manylinux2014_aarch64.manylinux_2_17_aarch64.manylinux_2_28_aarch64.whl.metadata (2.7 kB)
#15 6.097 Collecting attrs>=22.2.0 (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 6.226   Downloading attrs-25.4.0-py3-none-any.whl.metadata (10 kB)
#15 6.353 Collecting jsonschema-specifications>=2023.03.6 (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 6.411   Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl.metadata (2.9 kB)
#15 6.473 Collecting referencing>=0.28.4 (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 6.527   Downloading referencing-0.37.0-py3-none-any.whl.metadata (2.8 kB)
#15 6.814 Collecting rpds-py>=0.7.1 (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<6,>=4.0->streamlit->-r requirements.txt (line 1))
#15 6.893   Downloading rpds_py-0.27.1-cp311-cp311-manylinux_2_17_aarch64.manylinux2014_aarch64.whl.metadata (4.2 kB)
#15 7.005 Collecting six>=1.5 (from python-dateutil>=2.8.2->pandas<3,>=1.4.0->streamlit->-r requirements.txt (line 1))
#15 7.047   Downloading six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
#15 7.226 Downloading streamlit-1.50.0-py3-none-any.whl (10.1 MB)
#15 10.09    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10.1/10.1 MB 3.5 MB/s eta 0:00:00
#15 10.14 Downloading altair-5.5.0-py3-none-any.whl (731 kB)
#15 10.37    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 731.2/731.2 kB 3.2 MB/s eta 0:00:00
#15 10.42 Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
#15 10.48 Downloading cachetools-6.2.1-py3-none-any.whl (11 kB)
#15 10.52 Downloading click-8.3.0-py3-none-any.whl (107 kB)
#15 10.55    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 107.3/107.3 kB 3.7 MB/s eta 0:00:00
#15 10.60 Downloading gitpython-3.1.45-py3-none-any.whl (208 kB)
#15 10.62    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 208.2/208.2 kB 13.0 MB/s eta 0:00:00
#15 10.68 Downloading numpy-2.3.3-cp311-cp311-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl (14.6 MB)
#15 12.78    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 14.6/14.6 MB 7.6 MB/s eta 0:00:00
#15 12.83 Downloading packaging-25.0-py3-none-any.whl (66 kB)
#15 12.83    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 66.5/66.5 kB 91.7 MB/s eta 0:00:00
#15 12.88 Downloading pandas-2.3.3-cp311-cp311-manylinux_2_24_aarch64.manylinux_2_28_aarch64.whl (12.2 MB)
#15 14.86    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 12.2/12.2 MB 6.1 MB/s eta 0:00:00
#15 14.92 Downloading pillow-11.3.0-cp311-cp311-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl (6.0 MB)
#15 15.59    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 6.0/6.0 MB 9.0 MB/s eta 0:00:00
#15 15.64 Downloading protobuf-6.32.1-cp39-abi3-manylinux2014_aarch64.whl (322 kB)
#15 15.70    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 322.9/322.9 kB 5.3 MB/s eta 0:00:00
#15 15.75 Downloading pyarrow-21.0.0-cp311-cp311-manylinux_2_28_aarch64.whl (41.1 MB)
#15 20.89    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 41.1/41.1 MB 7.0 MB/s eta 0:00:00
#15 20.95 Downloading pydeck-0.9.1-py2.py3-none-any.whl (6.9 MB)
#15 21.67    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 6.9/6.9 MB 9.7 MB/s eta 0:00:00
#15 21.71 Downloading requests-2.32.5-py3-none-any.whl (64 kB)
#15 21.72    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 64.7/64.7 kB 10.8 MB/s eta 0:00:00
#15 21.79 Downloading tenacity-9.1.2-py3-none-any.whl (28 kB)
#15 21.85 Downloading toml-0.10.2-py2.py3-none-any.whl (16 kB)
#15 21.90 Downloading tornado-6.5.2-cp39-abi3-manylinux_2_17_aarch64.manylinux2014_aarch64.whl (444 kB)
#15 21.96    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 444.3/444.3 kB 7.6 MB/s eta 0:00:00
#15 22.00 Downloading typing_extensions-4.15.0-py3-none-any.whl (44 kB)
#15 22.00    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 44.6/44.6 kB 108.6 MB/s eta 0:00:00
#15 22.05 Downloading watchdog-6.0.0-py3-none-manylinux2014_aarch64.whl (79 kB)
#15 22.05    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 79.1/79.1 kB 369.1 MB/s eta 0:00:00
#15 22.10 Downloading certifi-2025.10.5-py3-none-any.whl (163 kB)
#15 22.12    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 163.3/163.3 kB 7.8 MB/s eta 0:00:00
#15 22.16 Downloading charset_normalizer-3.4.4-cp311-cp311-manylinux2014_aarch64.manylinux_2_17_aarch64.manylinux_2_28_aarch64.whl (147 kB)
#15 22.17    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 147.3/147.3 kB 18.2 MB/s eta 0:00:00
#15 22.23 Downloading gitdb-4.0.12-py3-none-any.whl (62 kB)
#15 22.23    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 62.8/62.8 kB 80.7 MB/s eta 0:00:00
#15 22.28 Downloading idna-3.11-py3-none-any.whl (71 kB)
#15 22.28    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 71.0/71.0 kB 121.0 MB/s eta 0:00:00
#15 22.33 Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
#15 22.33    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 134.9/134.9 kB 74.9 MB/s eta 0:00:00
#15 22.37 Downloading jsonschema-4.25.1-py3-none-any.whl (90 kB)
#15 22.38    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 90.0/90.0 kB 16.3 MB/s eta 0:00:00
#15 22.43 Downloading narwhals-2.8.0-py3-none-any.whl (415 kB)
#15 22.45    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 415.9/415.9 kB 19.6 MB/s eta 0:00:00
#15 22.50 Downloading python_dateutil-2.9.0.post0-py2.py3-none-any.whl (229 kB)
#15 22.52    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 229.9/229.9 kB 10.3 MB/s eta 0:00:00
#15 22.58 Downloading pytz-2025.2-py2.py3-none-any.whl (509 kB)
#15 22.67    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 509.2/509.2 kB 6.1 MB/s eta 0:00:00
#15 22.72 Downloading tzdata-2025.2-py2.py3-none-any.whl (347 kB)
#15 22.75    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 347.8/347.8 kB 9.7 MB/s eta 0:00:00
#15 22.80 Downloading urllib3-2.5.0-py3-none-any.whl (129 kB)
#15 22.81    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 129.8/129.8 kB 25.3 MB/s eta 0:00:00
#15 22.86 Downloading attrs-25.4.0-py3-none-any.whl (67 kB)
#15 22.87    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 67.6/67.6 kB 40.4 MB/s eta 0:00:00
#15 22.91 Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl (18 kB)
#15 22.96 Downloading markupsafe-3.0.3-cp311-cp311-manylinux2014_aarch64.manylinux_2_17_aarch64.manylinux_2_28_aarch64.whl (24 kB)
#15 23.01 Downloading referencing-0.37.0-py3-none-any.whl (26 kB)
#15 23.07 Downloading rpds_py-0.27.1-cp311-cp311-manylinux_2_17_aarch64.manylinux2014_aarch64.whl (381 kB)
#15 23.11    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 381.6/381.6 kB 9.7 MB/s eta 0:00:00
#15 23.16 Downloading six-1.17.0-py2.py3-none-any.whl (11 kB)
#15 23.21 Downloading smmap-5.0.2-py3-none-any.whl (24 kB)
#15 23.43 Installing collected packages: pytz, watchdog, urllib3, tzdata, typing-extensions, tornado, toml, tenacity, smmap, six, rpds-py, pyarrow, protobuf, pillow, packaging, numpy, narwhals, MarkupSafe, idna, click, charset_normalizer, certifi, cachetools, blinker, attrs, requests, referencing, python-dateutil, jinja2, gitdb, pydeck, pandas, jsonschema-specifications, gitpython, jsonschema, altair, streamlit
#15 29.11 Successfully installed MarkupSafe-3.0.3 altair-5.5.0 attrs-25.4.0 blinker-1.9.0 cachetools-6.2.1 certifi-2025.10.5 charset_normalizer-3.4.4 click-8.3.0 gitdb-4.0.12 gitpython-3.1.45 idna-3.11 jinja2-3.1.6 jsonschema-4.25.1 jsonschema-specifications-2025.9.1 narwhals-2.8.0 numpy-2.3.3 packaging-25.0 pandas-2.3.3 pillow-11.3.0 protobuf-6.32.1 pyarrow-21.0.0 pydeck-0.9.1 python-dateutil-2.9.0.post0 pytz-2025.2 referencing-0.37.0 requests-2.32.5 rpds-py-0.27.1 six-1.17.0 smmap-5.0.2 streamlit-1.50.0 tenacity-9.1.2 toml-0.10.2 tornado-6.5.2 typing-extensions-4.15.0 tzdata-2025.2 urllib3-2.5.0 watchdog-6.0.0
#15 29.11 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
#15 29.31
#15 29.31 [notice] A new release of pip is available: 24.0 -> 25.2
#15 29.31 [notice] To update, run: pip install --upgrade pip
#15 DONE 29.9s

#16 [stage-0 6/6] COPY . .
#16 DONE 0.0s

#17 exporting to image
#17 exporting layers
#17 exporting layers 7.9s done
#17 exporting manifest sha256:1b7d723d457e56559bc9b7991830f5de790e1f7fa8d2a595e4ee80ed81595bfe done
#17 exporting config sha256:79dc9725d634141cb14fdd3ad5d7ffb7839cadc8f6e7b473903cd3c62aacec8a done
#17 pushing layers
#17 ...

#18 [auth] teochenglim/streamlit-starter:pull,push token for registry-1.docker.io
#18 DONE 0.0s

#17 exporting to image
#17 pushing layers 117.4s done
#17 pushing manifest for docker.io/teochenglim/streamlit-starter:dev-chenglim.teo@sha256:1b7d723d457e56559bc9b7991830f5de790e1f7fa8d2a595e4ee80ed81595bfe
#17 pushing manifest for docker.io/teochenglim/streamlit-starter:dev-chenglim.teo@sha256:1b7d723d457e56559bc9b7991830f5de790e1f7fa8d2a595e4ee80ed81595bfe 2.5s done
#17 DONE 127.8s

#19 exporting cache to registry
#19 preparing build cache for export
#19 writing layer sha256:02ad5b6d6c1a042683fc0fc828e4b062e8763c49d3e838e5b8353c6757eac282
#19 ...

#20 [auth] teochenglim/streamlit-starter-cache:pull,push token for registry-1.docker.io
#20 DONE 0.0s

#19 exporting cache to registry
#19 writing layer sha256:02ad5b6d6c1a042683fc0fc828e4b062e8763c49d3e838e5b8353c6757eac282 2.9s done
#19 writing layer sha256:12f5b1252eedd1f38a32510e2bd37c3107983d9a8f1a53dc711d22d77b148f68
#19 writing layer sha256:12f5b1252eedd1f38a32510e2bd37c3107983d9a8f1a53dc711d22d77b148f68 1.4s done
#19 writing layer sha256:147b3ab273876ee8943c7d26fa96aca318a4c4e777287ed1b2950566cb22e780
#19 writing layer sha256:147b3ab273876ee8943c7d26fa96aca318a4c4e777287ed1b2950566cb22e780 1.3s done
#19 writing layer sha256:2384bfaebe794af6ad9fb624ab3ff9c2ca80b36dddc1b965934cbfdaf02befa4
#19 writing layer sha256:2384bfaebe794af6ad9fb624ab3ff9c2ca80b36dddc1b965934cbfdaf02befa4 117.7s done
#19 writing layer sha256:38d523192be9e47a301667a60114803027131e7722125474c200e2306d21b2c0
#19 writing layer sha256:38d523192be9e47a301667a60114803027131e7722125474c200e2306d21b2c0 1.3s done
#19 writing layer sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181
#19 writing layer sha256:c649c88aa374328f6e003fadc1797a88400519d00b7506928097ab4550115181 4.8s done
#19 writing layer sha256:e150ba8b67217c79dd90fc1f6a43e4a1c3dc62841e8393d16b4defca3afc81d3
#19 writing layer sha256:e150ba8b67217c79dd90fc1f6a43e4a1c3dc62841e8393d16b4defca3afc81d3 1.4s done
#19 writing layer sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412
#19 writing layer sha256:e363695fcb930d5f18449254c0052117582c3de4263c91575b0a9040c986e412 26.1s done
#19 writing layer sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7
#19 writing layer sha256:f1e71768c41483fe7e65904447b5a5745dbc69cf992212d1f4cfea37c75b36e7 12.4s done
#19 writing config sha256:1c45862cf2f2e87a84298905e91ebdb50fff055e0d6e8c7e105a0f65dc153980
#19 writing config sha256:1c45862cf2f2e87a84298905e91ebdb50fff055e0d6e8c7e105a0f65dc153980 1.4s done
#19 writing cache image manifest sha256:6413dc41665bd887ef8e5790cb7fff381c2fdc799ff4be8a5780f38bb661d71c
#19 preparing build cache for export 173.0s done
#19 writing cache image manifest sha256:6413dc41665bd887ef8e5790cb7fff381c2fdc799ff4be8a5780f38bb661d71c 2.4s done
#19 DONE 173.0s
------
 > importing cache manifest from docker.io/teochenglim/streamlit-starter-cache:latest:
------
Build [teochenglim/streamlit-starter] succeeded
Tags used in deployment:
 - teochenglim/streamlit-starter -> teochenglim/streamlit-starter:dev-chenglim.teo@sha256:1b7d723d457e56559bc9b7991830f5de790e1f7fa8d2a595e4ee80ed81595bfe
Starting deploy...
 - deployment.apps/streamlit-starter configured
 - service/streamlit-starter configured
Waiting for deployments to stabilize...
 - deployment/streamlit-starter: creating container app
    - pod/streamlit-starter-68ccb55848-8jb24: creating container app
^CCleaning up...
 - deployment.apps "streamlit-starter" deleted from default namespace
 - service "streamlit-starter" deleted from default namespace

chenglim.teo@Mac:~/code/htx/skaffold-test (main)$ skaffold dev
Generating tags...
 - teochenglim/streamlit-starter -> teochenglim/streamlit-starter:dev-chenglim.teo
Checking cache...
 - teochenglim/streamlit-starter: Found Remotely
Tags used in deployment:
 - teochenglim/streamlit-starter -> teochenglim/streamlit-starter:dev-chenglim.teo@sha256:1b7d723d457e56559bc9b7991830f5de790e1f7fa8d2a595e4ee80ed81595bfe
Starting deploy...
 - deployment.apps/streamlit-starter created
 - service/streamlit-starter created
Waiting for deployments to stabilize...
 - deployment/streamlit-starter: creating container app
    - pod/streamlit-starter-6579b8c9bd-4fqmp: creating container app
 - deployment/streamlit-starter is ready.
Deployments stabilized in 1 minute 8.073 seconds
Port forwarding deployment/streamlit-starter in namespace default, remote port 8501 -> http://127.0.0.1:8501
Listing files to watch...
 - teochenglim/streamlit-starter
Press Ctrl+C to exit
Watching for changes...
[app]
[app] Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.
[app]
[app]
[app]   You can now view your Streamlit app in your browser.
[app]
[app]   URL: http://0.0.0.0:8501
[app]
[app] 2025-10-15 06:33:34.724 Please replace `use_container_width` with `width`.
[app]
[app] `use_container_width` will be removed after 2025-12-31.
[app]
[app] For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.


```
