/**
 * Deployment script for PoLNFT contract
 * 
 * Run with:
 *   npx hardhat run scripts/deploy.js --network mumbai
 */
const path = require("path");
const fs = require("fs");

async function main() {
  console.log("Deploying PoLNFT contract to Polygon Mumbai...");

  // Get the contract factory
  const PoLNFT = await ethers.getContractFactory("PoLNFT");

  // Deploy the contract
  const polNFT = await PoLNFT.deploy();
  
  // Wait for deployment to be confirmed (ethers v6 syntax)
  await polNFT.waitForDeployment();
  
  // Get the contract address
  const contractAddress = await polNFT.getAddress();

  console.log("✅ PoLNFT deployed to:", contractAddress);

  // Save the address to a config file with error handling
  const config = {
    contractAddress: contractAddress,
    network: "mumbai",
    deployedAt: new Date().toISOString(),
  };

  try {
    // Use absolute path relative to project root
    const configPath = path.join(__dirname, "../backend/contract_config.json");
    
    // Ensure directory exists
    const configDir = path.dirname(configPath);
    if (!fs.existsSync(configDir)) {
      fs.mkdirSync(configDir, { recursive: true });
    }
    
    fs.writeFileSync(
      configPath,
      JSON.stringify(config, null, 2)
    );

    console.log("✅ Contract address saved to contract_config.json");
    console.log("📁 Config file path:", configPath);
  } catch (error) {
    console.error("⚠️ Failed to save contract config:", error.message);
    console.log("   Continuing anyway - make sure to save the address manually:");
    console.log("   CONTRACT_ADDRESS=" + contractAddress);
  }

  console.log("\nNext steps:");
  console.log("1. Update .env with CONTRACT_ADDRESS from above");
  console.log("2. Run: python ../scripts/verify_deployment.py");
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
