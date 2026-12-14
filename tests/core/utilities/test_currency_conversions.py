import pytest
import decimal

from web3 import Web3


def test_to_wei_rejects_a_fraction_of_one_wei() -> None:
    with pytest.raises(ValueError, match="integer number of wei"):
        Web3.to_wei(1.5, "wei")
    with pytest.raises(ValueError, match="integer number of wei"):
        Web3.to_wei(decimal.Decimal("0.00000000015"), "gwei")


def test_to_wei_accepts_whole_wei() -> None:
    assert Web3.to_wei(1, "wei") == 1
    assert Web3.to_wei(decimal.Decimal("2"), "wei") == 2
    assert Web3.to_wei(1, "gwei") == 10**9
    assert Web3.to_wei(decimal.Decimal("1.5"), "ether") == 15 * 10**17


@pytest.mark.parametrize("precision", [18, 28, 50])
@pytest.mark.parametrize(
    "amount", ["1.0000000000000000001", "1.0000000000000000000000000001"]
)
def test_to_wei_rejects_fraction_regardless_of_precision(
    precision: int, amount: str
) -> None:
    with decimal.localcontext() as ctx:
        ctx.prec = precision
        with pytest.raises(ValueError, match="integer number of wei"):
            Web3.to_wei(decimal.Decimal(amount), "ether")


@pytest.mark.parametrize("precision", [18, 28, 50])
def test_to_wei_preserves_whole_wei_regardless_of_precision(precision: int) -> None:
    with decimal.localcontext() as ctx:
        ctx.prec = precision
        assert (
            Web3.to_wei(decimal.Decimal("1.0000000000000000010"), "ether") == 10**18 + 1
        )


@pytest.mark.parametrize(
    "amount", ["NaN", "sNaN", "Infinity", "-Infinity", "1e-1000000000"]
)
def test_to_wei_rejects_non_finite_and_tiny_amounts(amount: str) -> None:
    with pytest.raises(ValueError, match="integer number of wei"):
        Web3.to_wei(decimal.Decimal(amount), "ether")
