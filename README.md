# 🧩 FedChain-ICPS: Blockchain-Secured Federated Learning for Industrial Cyber-Physical Systems

## 📘 Overview
**FedChain-ICPS** is a decentralized and blockchain-secured extension of **FedGA-Meta**, designed for secure, scalable, and trustworthy **Federated Learning (FL)** in **Industrial Cyber-Physical Systems (ICPS)**.  
It integrates a **multi-layer blockchain infrastructure** (MainChain + ShardChains) with **trust-aware verification**, **reputation-based consensus**, and **IPFS off-chain storage**, ensuring secure registration, model validation, and aggregation without centralized servers.

### 🔑 Key Contributions
- Multi-layer blockchain architecture (MainChain + ShardChains) for scalability and fault tolerance.  
- Smart contracts for **secure participant registration**, **model validation**, and **global aggregation**.  
- **Trust-aware verification** and **reputation mechanisms** to handle malicious and lazy participants.  
- **Integration with IPFS** for decentralized off-chain model storage.  
- **Resilient aggregation pipeline** combining local GA-based learning and blockchain-based consensus.  

---

## 🧱 Technologies & Dependencies
The framework uses both deep learning and blockchain-related Python libraries:

## 🧱 Technologies & Dependencies

FedChain-ICPS is implemented in **Python 3.9+** and combines deep learning, blockchain communication, and web-based coordination.

### Core Libraries
- **torch**, **torchvision**, **torchaudio** — Deep-learning framework (CUDA 11.8 compatible)  
- **pygad** — Genetic algorithm optimization for secure model aggregation  
- **cryptography** — Cryptographic primitives for digital signatures and block hashing  
- **ipfshttpclient** — Interface for decentralized model storage on IPFS  
- **Flask** — Lightweight web framework for blockchain node communication  
- **tenacity** — Retry mechanism for robust IPFS and socket connections  
- **scikit-learn** — Data preprocessing and evaluation metrics  
- **pandas**, **numpy**, **openpyxl** — Data analysis and export utilities  
- **psutil** — System monitoring for node resource tracking  

### Installation
Clone the repository and install the dependencies:
```bash
pip install -r requirements.txt
```
### 💡 Note:
For IPFS v0.4.23, extract the zip archive manually and specify its path before running the daemon.
Example:
```bash
ipfs init 
```
```bash
ipfs daemon
```
### ⚙️ Configuration Options (options.py)

The options.py file defines all configurable parameters for the FedChain project.
It uses Python’s built-in argparse library to parse command-line arguments, allowing you to easily modify the behavior of the system without changing the source code. You can start a simulation or an edge entity with custom parameters directly from the terminal:
```bash
python FedChain.py --id 5 --cpuMips 3000 --task mnist --number_of_edges 50
```
### 🔹 Description of Arguments

| Argument | Type | Default | Description |
|-----------|------|----------|-------------|
| `--id` | `int` | `1` | Unique identifier of the edge entity. |
| `--ipAddress` | `str` | `'localhost'` | IP address of the edge server. |
| `--port` | `int` | `2500` | TCP port used for edge–fog communication. |
| `--latitude` | `float` | `0.0` | Geographical latitude of the edge node. |
| `--longitude` | `float` | `0.0` | Geographical longitude of the edge node. |
| `--cpuMips` | `int` | `1000` | CPU processing capacity in MIPS (Million Instructions Per Second). |
| `--ramGB` | `int` | `4` | RAM capacity of the edge node (in GB). |
| `--storageGB` | `int` | `500` | Local storage size (in GB). |
| `--latencyMs` | `int` | `10` | Network latency between edge and fog (in ms). |
| `--networkB` | `int` | `100` | Network bandwidth in Mbps. |
| `--AiTask` | `str` | `'task1'` | AI task assigned to the edge node. |
| `--portFlask` | `int` | `8080` | Port number of the Flask web server running on the edge. |
| `--portIpfs` | `int` | `5001` | Port number of the IPFS node for decentralized storage. |
| `--nbR` | `int` | `200` | Number of request transactions in the local blockchain. |
| `--bsize` | `int` | `20` | Block size for blockchain transactions. |
| `--task` | `str` | `'mnist'` | Machine-learning task or dataset used for training. |
| `--number_of_edges` | `int` | `20` | Total number of edges participating in the federated learning process. |
| `--malicious_edges` | `float` | `0.2` | Fraction of malicious or adversarial edge nodes. |
| `--trust` | `int` | `20` | Number of trusted edges used in the consensus mechanism. |
| `--history` | `str` | `'History'` | Directory path for saving model versions and training history. |
| `--user` | `str` | `'bguendouzi'` | Project administrator or user name. |
| `--do_it` | `bool` | `False` | Whether to execute the FedChain consensus mechanism. |


## ⚙️ Device Configuration

Before launching any training phase, the project automatically detects the best available hardware device (GPU, Apple M-Series chip, or CPU) to execute the computations efficiently.

The device selection logic is handled as follows:

```python
os.environ['CUDA_LAUNCH_BLOCKING'] = '1'
use_cuda = torch.cuda.is_available()
use_mps = torch.backends.mps.is_available()

if use_cuda:
    device = torch.device("cuda")
elif use_mps:
    device = torch.device("mps")
else:
    device = torch.device("cpu")
```

## 🧩 Registration Phase

To execute the **registration phase** of the FedChain framework, simply run the following command from the project root directory:

```bash
python FedChain-Registration.py
```
```bash
python FedChain-Registration.py
```
```bash
python FL-Base-PoW.py
```
