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
