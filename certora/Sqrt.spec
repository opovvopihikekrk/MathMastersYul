methods {
    function mathMastersSqrtFirstHalf(uint256) external returns uint256 envfree;
    function solmateSqrtFirstHalf(uint256) external returns uint256 envfree;
    function exp22(uint256) external returns uint256 envfree;
    function exp2(uint256) external returns uint256 envfree;
}

invariant check_exp2(uint256 x)
    exp2(x) == exp22(x);