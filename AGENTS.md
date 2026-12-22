# EXP-021

Read README.md and docs/experiment.md. Permanent workflows use upstream Woodpecker YAML in .woodpecker/. job.yml selects the work and parameters. run_job.py only translates that request into a native CLI call; never implement another executor, scheduler, build policy or automatic task selection. Keep the GitHub orchestration in .github/workflows/ci.yml, independent of the selected build engine. Use one checkout, no automatic push/PR/merge CI, no packaging. Record measured outcomes. Only owner-authorized requests execute trusted repository code. No secrets in job parameters.
