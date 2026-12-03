// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;
/// @title PaperRegistry - immutable document fingerprint registry
/// @notice Stores SHA-256 fingerprints and minimal metadata, never research files.
contract PaperRegistry {
    struct Record { address registrant; uint64 timestamp; string title; bool exists; }
    mapping(bytes32 => Record) private records;
    event PaperRegistered(bytes32 indexed documentHash, address indexed registrant, uint256 timestamp, string title);
    error InvalidHash(); error AlreadyRegistered();
    function registerPaper(bytes32 documentHash, string calldata title) external returns (uint256) {
        if (documentHash == bytes32(0)) revert InvalidHash();
        if (records[documentHash].exists) revert AlreadyRegistered();
        records[documentHash] = Record(msg.sender, uint64(block.timestamp), title, true);
        emit PaperRegistered(documentHash, msg.sender, block.timestamp, title);
        return block.timestamp;
    }
    function verifyPaper(bytes32 documentHash) external view returns (bool exists, address registrant, uint256 timestamp, string memory title) {
        Record memory r = records[documentHash]; return (r.exists, r.registrant, r.timestamp, r.title);
    }
}
