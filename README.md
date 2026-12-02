<div align="center">

<img src="assets/hero.svg" alt="Yassmine Soufary — computer engineering student in Data Science and AI, open to a six-month PFE from February 2027" width="100%">

<br>

<a href="https://portfolio-yassmine-soufary.vercel.app">Portfolio&nbsp;↗</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/yassmine-soufary-3899202b3">LinkedIn&nbsp;↗</a> &nbsp;·&nbsp;
<a href="mailto:ysoufary19@gmail.com">Email&nbsp;↗</a>

</div>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/who-dark.svg">
  <img src="assets/sections/who-light.svg" alt="01 — Who I am" width="100%">
</picture>

I'm a final-year computer engineering student at Mundiapolis University in Casablanca, specialising in Data Science and AI.

What pulls me in is the part of AI that starts *after* the notebook works. Training a model is an afternoon. Putting it behind an API, into a container, onto a cluster, or making a chatbot stay on topic when someone tries to trip it up: that's where it becomes engineering, and that's where I like to work.

So most of what's below is systems rather than models: a classifier running as a small Kubernetes stack, an ML image I shrank by a third and made rebuild four times faster, a study assistant with guardrails, and a plant-monitoring rig that runs from ESP32 sensors to a live dashboard. Plus a small autonomous car that finished 2nd at the NXP Cup.

**Right now:** I'm looking for a six-month end-of-studies internship (PFE) starting in February 2027, in Data Science, machine learning or generative AI, in a team where models end up inside real products.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/explore-dark.svg">
  <img src="assets/sections/explore-light.svg" alt="02 — What I explore" width="100%">
</picture>

<img src="assets/explore-rag.svg" alt="Diagram: documents are embedded, relevant passages are retrieved, a language model generates an answer grounded in them" width="100%">

**Retrieval-augmented generation.** A fluent model still needs facts handed to it. Chunking, embeddings, retrieval quality and grounding are the parts I'm digging into and want to get properly good at.

**LLMs and generative AI.** Prompt design, guardrails, evaluation. StudyMate AI is my end-to-end attempt: prompt versions tested in a notebook, then a FastAPI and React app built around them.

**Machine learning and data.** Scikit-learn pipelines, tabular data, metrics that mean something. This is the side I'm still deepening, and I'd rather say so than pad it.

**Intelligent systems.** Models that have to live somewhere: behind an API, in a container, on a cluster, next to a sensor.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/build-dark.svg">
  <img src="assets/sections/build-light.svg" alt="03 — What I build" width="100%">
</picture>

<a href="https://github.com/yassmine-soufary/StudyMateIA"><img src="assets/projects/studymate.svg" alt="StudyMate AI: a study chatbot that stays on topic and admits what it doesn't know" width="100%"></a>

A course project (Mundiapolis, advanced AI applications) for a chatbot that helps students revise programming, algorithms, machine learning and web architecture. The interesting part is its behaviour: it keeps the conversation context, asks for clarification on vague questions, flags uncertainty instead of inventing answers, politely declines off-topic requests and resists prompt-injection attempts. Built in three phases: prompt versions prototyped and tested in a notebook, a FastAPI backend with tests, and a React interface. &nbsp;→ [Repository](https://github.com/yassmine-soufary/StudyMateIA)

<a href="https://github.com/yassmine-soufary/Kubernetes-Breast-Cancer"><img src="assets/projects/kubernetes.svg" alt="Kubernetes Breast Cancer: a machine learning stack running on Minikube" width="100%"></a>

A cloud-and-AI coursework project that runs a Breast Cancer Wisconsin classifier, and a regressor for mean tumour area, as a small Kubernetes stack on Minikube: a FastAPI service, a Streamlit interface, MinIO for model storage, Redis for caching and counters, a training Job, and an Ingress in front. It exercises ConfigMaps, Secrets, health probes, resource limits, HPA autoscaling, rolling updates and rollback, and compares a linear v1 model with a Random Forest v2. Educational use only, not a diagnostic tool. &nbsp;→ [Repository](https://github.com/yassmine-soufary/Kubernetes-Breast-Cancer)

<a href="https://github.com/yassmine-soufary/Dockerized-ML-Inference-API"><img src="assets/projects/docker.svg" alt="Dockerized ML Inference API: image size from 264 MB to 173 MB, rebuild from 11.8 s to 2.8 s" width="100%"></a>

Trains an income classifier on the Adult dataset (accuracy 87.7%, F1 72.6%, ROC AUC 93.0%), then asks the more interesting question: what makes the container image heavy and slow to rebuild? A slim base image, dependency layers ordered for caching, a `.dockerignore` and `pip --no-cache-dir` took it from about 264 MB to 173 MB (−34%) and rebuilds from about 11.8 s to 2.8 s. A Dive analysis reports 97% layer efficiency. &nbsp;→ [Repository](https://github.com/yassmine-soufary/Dockerized-ML-Inference-API)

<a href="https://github.com/yassmine-soufary/vertical-farming"><img src="assets/projects/farm.svg" alt="Vertical Farming: ESP32 sensors feeding a live dashboard" width="100%"></a>

A plant-monitoring platform: an ESP32 sends sensor readings every 10 seconds to a Node.js API (JWT auth, Socket.io for live updates) that feeds a React dashboard with charts and alerts. A "plant assistant" answers from the sensor state, rule-based by default with an optional LLM mode, and a sensor simulator (normal, drought, heat) lets it run without hardware. &nbsp;→ [Repository](https://github.com/yassmine-soufary/vertical-farming)

<a href="https://github.com/yassmine-soufary/stock-ia-management-"><img src="assets/projects/stock.svg" alt="StockAppAI: stock levels and automatic supplier alerts" width="100%"></a>

StockAppAI manages products and tracks stock against healthy, medium and critical thresholds, produces an inventory analysis summary, and sends automatic e-mail alerts to suppliers while keeping a history of what was sent. FastAPI and SQLAlchemy behind a lightweight web interface. &nbsp;→ [Repository](https://github.com/yassmine-soufary/stock-ia-management-)

<a href="https://github.com/yassmine-soufary/navette-pro"><img src="assets/projects/navette.svg" alt="Navette Pro: university shuttle tracking with live GPS" width="100%"></a>

A university shuttle platform with three roles (student, driver, administrator): live bus location, arrival-time estimates, notifications, overcrowding reports, structured complaints, trip history and administrator statistics. Spring Boot REST backend, MySQL, JavaScript frontend. &nbsp;→ [Repository](https://github.com/yassmine-soufary/navette-pro)

**Smaller experiments:** an [Iris classification API with Redis](https://github.com/yassmine-soufary/L-API-iris-et-une-base-de-donn-es) (FastAPI, Docker Compose, testing what survives a restart) and the [source of my portfolio](https://github.com/yassmine-soufary/portfolio-yassmine-soufary), live at [portfolio-yassmine-soufary.vercel.app](https://portfolio-yassmine-soufary.vercel.app).

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/toolkit-dark.svg">
  <img src="assets/sections/toolkit-light.svg" alt="04 — My toolkit" width="100%">
</picture>

<img src="assets/toolkit.svg" alt="Toolkit. Programming: Python, Java, JavaScript, SQL, C. AI and data: machine learning, Scikit-learn, NumPy, Pandas, generative AI, LLMs, RAG. Development: FastAPI, Flask, React, HTML, CSS. Infrastructure: Docker, Kubernetes, Git, GitHub." width="100%">

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/beyond-dark.svg">
  <img src="assets/sections/beyond-light.svg" alt="05 — Beyond the code" width="100%">
</picture>

<img src="assets/nxp.svg" alt="NXP Cup 2025, 2nd place: an autonomous car driven by a line-scan camera and a PID loop" width="100%">

A line-scan camera reads the track and a PID loop turns that into steering. Placing second in the NXP Cup 2025 was the moment control theory stopped being a course and started being a car.

**Student life.** Secretary and treasurer of GENTECH, vice-president of Legends (student associations).

**Competitions and events.** CTF competitions, GITEX Marrakech.

**Field work.** A five-month full-stack developer internship at Laboratoire Zenith Pharma: an equipment-management web application (PHP 8, MySQL) with role-based access, a statistics dashboard and auto-generated discharge sheets.

<img src="assets/activity.svg" alt="Public GitHub activity over the last twelve months, drawn as a signal" width="100%">

<sub>My public GitHub activity as a signal, rebuilt every day by a workflow in this repository.</sub>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sections/connect-dark.svg">
  <img src="assets/sections/connect-light.svg" alt="06 — Let's connect" width="100%">
</picture>

The fastest way to reach me is LinkedIn or e-mail. The portfolio has the longer version of everything above.

<div align="center">

<a href="https://www.linkedin.com/in/yassmine-soufary-3899202b3"><b>LinkedIn&nbsp;↗</b></a> &nbsp;·&nbsp;
<a href="https://portfolio-yassmine-soufary.vercel.app"><b>Portfolio&nbsp;↗</b></a> &nbsp;·&nbsp;
<a href="mailto:ysoufary19@gmail.com"><b>ysoufary19@gmail.com</b></a>

<br><br>

<img src="assets/footer.svg" alt="Let's talk. Six-month PFE starting February 2027, Data Science and AI, Casablanca" width="100%">

</div>
