var project = "meu-app"
var build_dir = "dist"
var deploy_enabled = "true"

workflow build_project {
  step install {
    run "npm install"
  }

  step lint {
    run "npm run lint"
    depends install
  }

  step test {
    run "npm test"
    depends lint
  }

  step build {
    run "npm run build --project $project"
    depends test
  }

  step deploy {
    run "scp -r $build_dir server:/var/www/$project"
    depends build
    only_if deploy_enabled {
      run "echo Deploy habilitado para $project"
    }
  }
}
