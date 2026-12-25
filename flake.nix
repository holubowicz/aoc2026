{
    inputs = {
        nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    };
    outputs = { self, nixpkgs }:
    let
        systems = [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
        forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f system nixpkgs.legacyPackages.${system});
    in
    {
        devShells = forAllSystems (_: pkgs: {
            default = pkgs.mkShell {
                name = "aocdotpy-dev";
                packages = with pkgs; [
                    python315
                    ruff
                ];
            };
        });
    };
}