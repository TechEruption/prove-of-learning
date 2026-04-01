// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/**
 * @title PoLNFT
 * @dev ERC-721 NFT contract for Proof of Learning on Polygon Mumbai testnet
 */
contract PoLNFT is ERC721URIStorage, Ownable {
    uint256 private _tokenIdCounter;

    /**
     * @dev Proof record structure stored on-chain
     */
    struct ProofRecord {
        address learner;          // Wallet address of the learner
        string skill;             // Skill demonstrated (e.g., "DSA", "backend")
        uint8 score;              // Score achieved (0-100)
        bytes32 proofHash;        // SHA-256 hash of (user_id + challenge_id + score + timestamp)
        uint256 timestamp;        // Block timestamp of minting
    }

    // Mapping from tokenId to ProofRecord
    mapping(uint256 => ProofRecord) public proofs;

    /**
     * @dev Event emitted when a proof is minted
     */
    event ProofMinted(
        uint256 indexed tokenId,
        address indexed learner,
        string skill,
        uint8 score,
        bytes32 proofHash,
        uint256 timestamp
    );

    /**
     * @dev Constructor initializes the ERC721 token
     */
    constructor() ERC721("ProofOfLearning", "POL") {}

    /**
     * @dev Mint a new proof NFT
     * @param learner Address of the learner
     * @param skill Skill type (e.g., "DSA", "backend")
     * @param score Score achieved (0-100)
     * @param proofHash SHA-256 hash of proof data
     * @param tokenURI Metadata URI for the NFT (IPFS or centralized)
     * @return tokenId The ID of the newly minted NFT
     */
    function mintProof(
        address learner,
        string memory skill,
        uint8 score,
        bytes32 proofHash,
        string memory tokenURI
    ) external onlyOwner returns (uint256) {
        uint256 tokenId = _tokenIdCounter++;

        // Mint the NFT to the learner
        _safeMint(learner, tokenId);

        // Set the token URI (metadata)
        _setTokenURI(tokenId, tokenURI);

        // Store the proof record
        proofs[tokenId] = ProofRecord(
            learner,
            skill,
            score,
            proofHash,
            block.timestamp
        );

        // Emit event
        emit ProofMinted(tokenId, learner, skill, score, proofHash, block.timestamp);

        return tokenId;
    }

    /**
     * @dev Verify if a proof hash matches the stored hash for a token
     * @param tokenId The token ID to verify
     * @param proofHash The proof hash to verify against
     * @return True if the hashes match, false otherwise
     */
    function verifyProof(uint256 tokenId, bytes32 proofHash)
        external
        view
        returns (bool)
    {
        require(proofs[tokenId].learner != address(0), "Token does not exist");
        return proofs[tokenId].proofHash == proofHash;
    }

    /**
     * @dev Get proof record for a token
     * @param tokenId The token ID
     * @return The ProofRecord struct
     */
    function getProof(uint256 tokenId)
        external
        view
        returns (ProofRecord memory)
    {
        require(proofs[tokenId].learner != address(0), "Token does not exist");
        return proofs[tokenId];
    }

    /**
     * @dev Get the current token counter (total tokens)
     * @return The current token ID counter
     */
    function getTotalSupply() external view returns (uint256) {
        return _tokenIdCounter;
    }
}
