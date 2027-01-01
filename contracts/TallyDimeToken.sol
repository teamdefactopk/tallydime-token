// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/**
 * @title TallyDime (TLDIME)
 * @notice Fixed-supply BEP-20 utility and payment credit for apps, ERP,
 *         subscriptions, vouchers, discounts, barter, and in-app credits.
 * @dev Sharia-conscious by construction:
 *      - No interest, yield, staking, or rebasing mechanics.
 *      - No mint, burn, blacklist, pause, or fee-changing admin functions.
 *      - Entire supply is minted once to a designated treasury at deployment.
 *      - No Ownable/upgradeable proxy; no hidden administrative control.
 *      - NOT legal tender, NOT a fiat peg, NOT an investment product.
 */
contract TallyDimeToken is ERC20 {
    uint256 public constant INITIAL_SUPPLY = 100_000_000 * 10 ** 18;

    constructor(address treasury) ERC20("TallyDime", "TLDIME") {
        require(treasury != address(0), "TallyDime: treasury is zero address");
        _mint(treasury, INITIAL_SUPPLY);
    }
}
