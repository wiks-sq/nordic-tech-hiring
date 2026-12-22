<!-- below: kept as is by the weekly update -->

## Nordic tech hiring, December 2026

Who posts tech jobs in Sweden, Norway, Denmark and Finland: employers hiring for themselves, or agencies and consultancies?

![357 direct roles, 501 from agencies and consultancies](chart.png)

Of 858 open tech roles on 22 December 2026, 501 came from agencies and consultancies (58.4%) and 357 from 138 employers hiring for themselves.

| Country | Direct roles | Agency or consultancy roles | Agency or consultancy share | Direct employers |
|---|--:|--:|--:|--:|
| Sweden | 230 | 357 | 60.8% | 88 |
| Norway | 29 | 86 | 74.8% | 14 |
| Denmark | 68 | 39 | 36.4% | 25 |
| Finland | 42 | 28 | 40.0% | 19 |

A role open in two countries counts in both, so the country rows add up to more than the total.

Full report with charts: https://hiring.marginnotes.me/reports/nordic-tech-december-2026/?ref=gh-nordic

### The data

[`nordic-tech-hiring-december-2026.csv`](nordic-tech-hiring-december-2026.csv) is one long table with the columns `section`, `item`, `metric` and `value`.

[`roles.csv`](roles.csv) has one row for each of the 858 counted roles: company, group (direct, or agency or consultancy), countries, area, role type, days since the ad was published, and the job system. It has no job titles or links. Run `python3 recount.py` to recount the main figures from it.

| Section | What it holds |
|---|---|
| `funnel` | How many ads were read, removed at each step, and counted |
| `total`, `country` | Direct and agency roles, and the agency share |
| `employer` | Every direct employer: open tech roles, published in the last 30 days, published over 90 days ago |
| `place`, `role_type` | Roles by area and by kind of job |
| `seniority` | Direct roles with a senior or junior word in the title |
| `ad_age` | Days since the ad was published |

```python
import pandas as pd
d = pd.read_csv("nordic-tech-hiring-december-2026.csv")
d[(d.section == "employer") & (d.metric == "in_house_roles")].sort_values("value", ascending=False).head(20)
```

### Method

1. We read the public job boards of employers on nine recruiting systems (Teamtailor, SmartRecruiters, Greenhouse, Recruitee, Lever, Ashby, Personio, Workable, Workday). 1,076 boards had 10,932 open ads in the four countries.
2. 1,288 ads had a tech job title. We removed 111 that were not tech jobs or were internships, sales roles or open applications, 159 published over a year ago, 48 from aggregators, AI-training gigs and boards that post one remote job country after country, and 29 on test boards.
3. We counted repeats once (83 removed). The same title at the same place stays as separate roles only if the ad texts differ.
4. We labelled every company and read through all the names by hand. Each is either a direct employer, or an agency or consultancy (recruiters, staffing firms, IT and engineering consultancies, digital agencies).

### Limits

- This is not a random sample or the whole market. Employers on other systems are missing, and so are many public-sector jobs.
- Five firms posted 242 of the 501 agency and consultancy roles. Without them the share is 42.0%.
- A consultancy ad can be for its own permanent staff.
- Ad age is not time to hire. Reposted ads look new and filled roles drop out.

Job titles and links are not included here.

### License

[CC BY 4.0](LICENSE) for the December aggregates and `roles.csv`. Credit "Hiring in Europe" and link to the report. The weekly lists link to the employers' own ads, which remain theirs.

Useful to you? [Buy me a coffee](https://buymeacoffee.com/wikssq).
