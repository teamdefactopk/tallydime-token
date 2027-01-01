const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("TallyDimeToken (TLDIME)", function () {
  const INITIAL_SUPPLY = ethers.parseUnits("100000000", 18);

  it("has the correct name, symbol, decimals, and fixed supply", async function () {
    const [treasury] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("TallyDimeToken");
    const token = await Token.deploy(treasury.address);
    await token.waitForDeployment();

    expect(await token.name()).to.equal("TallyDime");
    expect(await token.symbol()).to.equal("TLDIME");
    expect(await token.decimals()).to.equal(18);
    expect(await token.INITIAL_SUPPLY()).to.equal(INITIAL_SUPPLY);
    expect(await token.totalSupply()).to.equal(INITIAL_SUPPLY);
    expect(await token.balanceOf(treasury.address)).to.equal(INITIAL_SUPPLY);
  });

  it("rejects a zero treasury address", async function () {
    const Token = await ethers.getContractFactory("TallyDimeToken");
    await expect(Token.deploy(ethers.ZeroAddress)).to.be.revertedWith(
      "TallyDime: treasury is zero address"
    );
  });

  it("transfers without any transfer fee and has no admin/mint surface", async function () {
    const [treasury, recipient] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("TallyDimeToken");
    const token = await Token.deploy(treasury.address);
    await token.waitForDeployment();

    const amount = ethers.parseUnits("250", 18);
    await expect(token.transfer(recipient.address, amount))
      .to.emit(token, "Transfer")
      .withArgs(treasury.address, recipient.address, amount);
    expect(await token.balanceOf(recipient.address)).to.equal(amount);
    expect(await token.totalSupply()).to.equal(INITIAL_SUPPLY);

    const abi = Token.interface.fragments.map((f) => f.name);
    for (const forbidden of ["mint", "burn", "blacklist", "pause", "setFee", "owner", "upgradeTo"]) {
      expect(abi, `unexpected ${forbidden} function`).to.not.include(forbidden);
    }
  });
});
