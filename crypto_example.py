
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("https://sepolia.infura.io/v3/YOUR_INFURA_ID"))
if not w3.is_connected():
    raise ConnectionError("Network connection failed!")

PRIVATE_KEY = "0xYOUR_PRIVATE_KEY"
SENDER = "0xYourWalletAddress"
CONTRACT_ADDRESS = "0xDeployedContractAddress"

ABI = [{"inputs": [{"name": "_value", "type": "uint256"}], "name": "set", "outputs": [], "stateMutability": "nonpayable", "type": "function"}]

contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=ABI)

nonce = w3.eth.get_transaction_count(SENDER)
tx = contract.functions.set(42).build_transaction({
    "from": SENDER,
    "nonce": nonce,
    "gas": 200000,
    "gasPrice": w3.eth.gas_price
})

signed_tx = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

print(f"Transaction sent: {tx_hash.hex()}")
# this comment is a test comment to do my second commit for this toturial! :D
