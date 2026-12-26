<!-- Copy of ~/workspace/dow4-campaign/README.md. Edit the source, then run tools/sync.py. -->

# DoW4 campaign: Ashes of the Machine

A small single-player campaign for Dawn of War IV made of our own scripted missions on the game's maps.
Three missions with cutscenes, started from the game's campaign screen; nobody has played them by hand yet.

![cutscenes](docs/img/campaign.jpg)

The plan and what is tested: [docs/plan.md](docs/plan.md), [docs/tests.md](docs/tests.md).

    tools/build_mission.py missions/m01.json        # compile a mission spec into out/ (game data: never publish)
    tools/boxtest.sh missions/m01.json NAME win     # build and run one mission in the windowless sandbox
    tools/boxcampaign.sh campaigns/ashes.json NAME  # run the campaign from its first mission to its end

    tools/batch.sh "boxtest.sh ..." "..."           # several runs in one hold of the shared sandbox
    tools/package.sh                                # out/ashes-campaign.zip, to unpack into the game folder

    # plugin (adds the campaign to the campaign screen)
    dotnet build plugin -c Release -p:RefDir=$PWD/../dow4-mods/ref -o build

Needs `../dow4-mods` (game dump, reference assemblies, sandbox tools) and its `campaign` branch checked out as
`../dow4-mods-campaign` (Custom Maps and AutoPlay with campaign support).
