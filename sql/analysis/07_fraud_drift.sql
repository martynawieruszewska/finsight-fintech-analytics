/*
===============================================================================
FinSight - Fraud Drift Analysis
===============================================================================
Purpose:
    - Compares merchant categories affected by chip fraud before 2017 and in 2017.
    - Uses only the development period (before 2018), so the validation and
      test years stay untouched.
===============================================================================
*/

-- =============================================================================
-- 1. Chip Fraud by Merchant Category
-- =============================================================================

select
	m.mcc_key,
	m.mcc,
	m.description,
	count(*) filter (where f.transaction_timestamp < '2017-01-01') as frauds_before_2017,
	count(*) filter (where f.transaction_timestamp >= '2017-01-01') as frauds_2017
from analytics.fact_transactions f
join analytics.dim_mcc m
	on f.mcc_key = m.mcc_key
where f.is_fraud is true
	and f.use_chip = 'Chip Transaction'
	and f.transaction_timestamp < '2018-01-01'
group by m.mcc_key, m.mcc, m.description
order by frauds_2017 desc, frauds_before_2017 desc, m.mcc;


-- =============================================================================
-- 2. Control Totals
-- =============================================================================

select
	count(*) filter (where transaction_timestamp < '2017-01-01') as total_before_2017,
	count(*) filter (where transaction_timestamp >= '2017-01-01') as total_2017
from analytics.fact_transactions
where is_fraud is true
	and use_chip = 'Chip Transaction'
	and transaction_timestamp < '2018-01-01';



-- =============================================================================
-- 3. Department Stores Fraud by Channel
-- =============================================================================

select
	f.use_chip,
	count(*) filter (where f.transaction_timestamp < '2017-01-01') as frauds_before_2017,
	count(*) filter (where f.transaction_timestamp >= '2017-01-01') as frauds_2017
from analytics.fact_transactions f
join analytics.dim_mcc m
	on f.mcc_key = m.mcc_key
where f.is_fraud is true
	and m.mcc = 5311
	and f.transaction_timestamp < '2018-01-01'
group by f.use_chip
order by f.use_chip;


-- =============================================================================
-- 4. Fraud by Year and Channel
-- =============================================================================

select
	extract(year from transaction_timestamp)::int as year,
	count(*) filter (where use_chip = 'Online Transaction') as online_frauds,
	count(*) filter (where use_chip = 'Chip Transaction') as chip_frauds,
	count(*) filter (where use_chip = 'Swipe Transaction') as swipe_frauds
from analytics.fact_transactions
where is_fraud is true
	and transaction_timestamp < '2018-01-01'
group by extract(year from transaction_timestamp)
order by year;