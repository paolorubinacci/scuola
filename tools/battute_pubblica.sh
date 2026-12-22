# usato da .github/workflows/battute.yml: riparte ogni volta dall'ultima versione del sito, così più lavori insieme non si pestano i piedi
git remote set-url origin "https://x-access-token:$TOK@github.com/$GITHUB_REPOSITORY"
for i in $(seq 12); do
  git fetch -q --depth=1 origin main && git reset -q --hard origin/main && python tools/battute_io.py chiudi /tmp/reg && python tools/griglia.py && python tools/pwa.py > /dev/null \
    && git add lavori groove sw.js && { git diff --cached --quiet && exit 0; git commit -q -m "Groove: $COSA"; } && git push -q origin HEAD:main && exit 0
  sleep $((RANDOM % 15 + 3))
done
exit 1
