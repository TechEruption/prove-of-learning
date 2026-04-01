require("@nomicfoundation/hardhat-toolbox");
require("dotenv").config();

module.exports = {
  solidity: "0.8.20",
  networks: {
    mumbai: {
      url: process.env.POLYGON_RPC_URL || "https://rpc-mumbai.maticvigil.com",
      accounts: process.env.PRIVATE_KEY && process.env.PRIVATE_KEY.length > 10 
        ? [process.env.PRIVATE_KEY]
        : ["0x0000000000000000000000000000000000000000000000000000000000000001"], // Dummy key for testing
      chainId: 80001,
    },
    hardhat: {
      chainId: 31337,
    },
  },
  etherscan: {
    apiKey: process.env.POLYGONSCAN_API_KEY || "",
  },
};
