"""
LESSON 3: CLOUD DATA ARCHITECTURE
Best practices for designing scalable data pipelines

TRM Cloudata - Data Engineering Training
Target Audience: Mid to Senior Data Engineers
"""

import json
from typing import Dict, List, Any
from datetime import datetime
import hashlib

print("=" * 80)
print("LESSON 3: CLOUD DATA ARCHITECTURE")
print("=" * 80)

# =============================================================================
# SECTION 1: Cloud Data Architecture Fundamentals
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 1: Cloud Data Architecture Fundamentals")
print("=" * 80)

fundamentals = """
1. CORE PRINCIPLES OF CLOUD DATA ARCHITECTURE
----------------------------------------------

A. SCALABILITY
   - Horizontal Scaling: Add more nodes/instances
   - Vertical Scaling: Increase resources of existing nodes
   - Auto-scaling: Dynamic resource allocation based on load
   
B. RELIABILITY
   - High Availability: 99.99% uptime targets
   - Fault Tolerance: Handle component failures gracefully
   - Disaster Recovery: Backup and restore strategies
   
C. PERFORMANCE
   - Low Latency: Response time < 100ms for critical operations
   - High Throughput: Process millions of records/second
   - Efficient Resource Usage: Optimize cost per transaction
   
D. SECURITY
   - Data Encryption: At rest and in transit
   - Access Control: Role-based and attribute-based
   - Audit Logging: Track all data access and modifications
   
E. MAINTAINABILITY
   - Infrastructure as Code: Terraform, CloudFormation
   - Monitoring & Observability: Metrics, logs, traces
   - Documentation: Architecture diagrams, runbooks

2. CLOUD DATA STORAGE OPTIONS
------------------------------

A. DATA LAKES
   - Purpose: Store raw, unprocessed data
   - Format: Parquet, Avro, ORC, JSON
   - Examples: AWS S3, Azure Data Lake, Google Cloud Storage
   - Use Case: Long-term storage, data archives, ML training data
   
B. DATA WAREHOUSES
   - Purpose: Structured data for analytics
   - Examples: Snowflake, BigQuery, Redshift
   - Use Case: Business intelligence, reporting, OLAP
   
C. NOSQL DATABASES
   - Purpose: Flexible schema, high-speed operations
   - Types: Document (MongoDB), Key-Value (Redis), Column (Cassandra)
   - Use Case: Real-time applications, caching, session management
   
D. RELATIONAL DATABASES
   - Purpose: ACID transactions, complex queries
   - Examples: PostgreSQL, MySQL, SQL Server
   - Use Case: Transactional systems, operational data stores

3. DATA PIPELINE PATTERNS
--------------------------

A. BATCH PROCESSING
   - Schedule: Hourly, daily, weekly
   - Tools: Apache Spark, AWS Glue, Azure Data Factory
   - Use Case: Historical analysis, data aggregation
   
B. STREAM PROCESSING
   - Real-time: < 1 second latency
   - Tools: Apache Kafka, AWS Kinesis, Azure Event Hubs
   - Use Case: Real-time analytics, fraud detection, monitoring
   
C. LAMBDA ARCHITECTURE
   - Batch Layer: Historical data processing
   - Speed Layer: Real-time data processing
   - Serving Layer: Merge results for queries
   
D. KAPPA ARCHITECTURE
   - Single streaming pipeline for all data
   - Simpler than Lambda, but more demanding
   - Use Case: When real-time is priority

4. DATA MODELING APPROACHES
----------------------------

A. STAR SCHEMA
   - Central fact table with dimension tables
   - Simple, denormalized, query-optimized
   - Use Case: Data warehouses, BI tools
   
B. SNOWFLAKE SCHEMA
   - Normalized dimension tables
   - Saves storage, more complex queries
   - Use Case: When normalization is important
   
C. DATA VAULT
   - Hubs, Links, and Satellites
   - Highly scalable and auditable
   - Use Case: Enterprise data warehouses
   
D. DIMENSIONAL MODELING
   - Fact and dimension tables
   - Optimized for analytical queries
   - Use Case: OLAP systems
"""

print(fundamentals)

# =============================================================================
# SECTION 2: Data Pipeline Design Patterns
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 2: Data Pipeline Design Patterns")
print("=" * 80)

print("\n2.1 ETL vs ELT")
print("-" * 80)

etl_elt_comparison = """
ETL (Extract, Transform, Load)
-------------------------------
1. Extract data from source
2. Transform data in staging area
3. Load transformed data to target

Pros:
- Data is clean before loading
- Less storage in target system
- Better for on-premise systems

Cons:
- Slower (transform before load)
- Less flexibility for ad-hoc analysis
- More complex pipeline

ELT (Extract, Load, Transform)
-------------------------------
1. Extract data from source
2. Load raw data to target
3. Transform within target system

Pros:
- Faster loading (raw data)
- Raw data available for analysis
- Leverage cloud compute power
- More flexible for changing requirements

Cons:
- Requires powerful target system
- More storage needed
- Data quality issues in target

RECOMMENDATION FOR CLOUD:
Use ELT pattern with cloud data warehouses (Snowflake, BigQuery, Redshift)
They are designed to handle transformation efficiently.
"""

print(etl_elt_comparison)

# =============================================================================
# SECTION 3: Practical Data Pipeline Design
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 3: Practical Data Pipeline Design")
print("=" * 80)

print("\n3.1 DATA PIPELINE COMPONENTS")
print("-" * 80)

class DataPipelineComponents:
    """
    Example of a well-structured data pipeline with components.
    """
    
    def __init__(self, pipeline_name: str, config: Dict[str, Any]):
        self.pipeline_name = pipeline_name
        self.config = config
        self.metadata = {
            'created_at': datetime.now().isoformat(),
            'version': '1.0.0',
            'status': 'initialized'
        }
    
    def extract(self, source: str) -> List[Dict]:
        """
        Extract data from source.
        
        Best Practices:
        - Use incremental extraction (timestamps, watermarks)
        - Handle connection failures with retries
        - Log extraction metrics (rows, duration)
        - Validate source data format
        """
        print(f"\n[EXTRACT] Reading from {source}")
        
        # Simulated data extraction
        data = [
            {'id': 1, 'value': 100, 'timestamp': '2026-01-11T10:00:00'},
            {'id': 2, 'value': 200, 'timestamp': '2026-01-11T11:00:00'},
            {'id': 3, 'value': 300, 'timestamp': '2026-01-11T12:00:00'}
        ]
        
        print(f"Extracted {len(data)} records")
        return data
    
    def validate(self, data: List[Dict]) -> bool:
        """
        Validate data quality.
        
        Best Practices:
        - Check for null values in required fields
        - Validate data types
        - Check for duplicates
        - Verify referential integrity
        - Log validation failures
        """
        print("\n[VALIDATE] Checking data quality")
        
        if not data:
            print("❌ No data to validate")
            return False
        
        required_fields = ['id', 'value', 'timestamp']
        for record in data:
            if not all(field in record for field in required_fields):
                print(f"❌ Missing required fields in record: {record}")
                return False
        
        print(f"✓ Validated {len(data)} records")
        return True
    
    def transform(self, data: List[Dict]) -> List[Dict]:
        """
        Transform data.
        
        Best Practices:
        - Keep transformations idempotent
        - Handle edge cases gracefully
        - Add derived columns
        - Standardize data formats
        - Add data lineage information
        """
        print("\n[TRANSFORM] Applying transformations")
        
        transformed_data = []
        for record in data:
            transformed = {
                'id': record['id'],
                'value': record['value'],
                'value_squared': record['value'] ** 2,
                'timestamp': record['timestamp'],
                'processed_at': datetime.now().isoformat(),
                'pipeline_id': self.pipeline_name,
                # Add data lineage
                'source_hash': hashlib.md5(
                    json.dumps(record, sort_keys=True).encode()
                ).hexdigest()
            }
            transformed_data.append(transformed)
        
        print(f"Transformed {len(transformed_data)} records")
        return transformed_data
    
    def load(self, data: List[Dict], target: str):
        """
        Load data to target.
        
        Best Practices:
        - Use batch loading when possible
        - Implement upsert logic (update or insert)
        - Handle duplicate keys
        - Use transactions for consistency
        - Log load metrics
        """
        print(f"\n[LOAD] Loading to {target}")
        
        # Simulated loading
        batch_size = 1000
        for i in range(0, len(data), batch_size):
            batch = data[i:i+batch_size]
            print(f"Loading batch {i//batch_size + 1}: {len(batch)} records")
        
        print(f"✓ Successfully loaded {len(data)} records to {target}")
    
    def run(self):
        """
        Execute the complete pipeline.
        
        Best Practices:
        - Implement error handling at each stage
        - Log pipeline execution metrics
        - Send alerts on failures
        - Update pipeline metadata
        - Enable pipeline monitoring
        """
        print(f"\n{'='*60}")
        print(f"EXECUTING PIPELINE: {self.pipeline_name}")
        print(f"{'='*60}")
        
        try:
            # Extract
            data = self.extract(self.config['source'])
            
            # Validate
            if not self.validate(data):
                raise ValueError("Data validation failed")
            
            # Transform
            transformed_data = self.transform(data)
            
            # Load
            self.load(transformed_data, self.config['target'])
            
            # Update metadata
            self.metadata['status'] = 'completed'
            self.metadata['completed_at'] = datetime.now().isoformat()
            self.metadata['records_processed'] = len(transformed_data)
            
            print(f"\n✓ Pipeline completed successfully")
            print(f"Metadata: {json.dumps(self.metadata, indent=2)}")
            
        except Exception as e:
            self.metadata['status'] = 'failed'
            self.metadata['error'] = str(e)
            print(f"\n❌ Pipeline failed: {e}")
            raise

# Example usage
config = {
    'source': 's3://bucket/data/raw/',
    'target': 'snowflake://warehouse/schema/table'
}

pipeline = DataPipelineComponents('sales_daily_pipeline', config)
pipeline.run()

# =============================================================================
# SECTION 4: Data Partitioning Strategies
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 4: Data Partitioning Strategies")
print("=" * 80)

partitioning_strategies = """
1. TIME-BASED PARTITIONING
---------------------------
Structure: year=2026/month=01/day=11/data.parquet

Pros:
- Natural for time-series data
- Easy to prune old data
- Efficient for date-range queries

Example:
/data/sales/year=2026/month=01/day=11/part-001.parquet
/data/sales/year=2026/month=01/day=12/part-001.parquet

Use Case: Logs, events, transactions


2. HASH PARTITIONING
---------------------
Partition by hash(key) % num_partitions

Pros:
- Even distribution
- Good for parallel processing
- No hotspots

Cons:
- No natural ordering
- Harder to query specific partitions

Use Case: User data, distributed systems


3. RANGE PARTITIONING
----------------------
Partition by value ranges (0-1000, 1000-2000, etc.)

Pros:
- Good for ordered data
- Efficient range queries
- Predictable distribution

Cons:
- Can create hotspots
- Needs rebalancing

Use Case: Numeric data, IDs


4. LIST PARTITIONING
--------------------
Partition by specific values (region=US, region=EU, etc.)

Pros:
- Natural data grouping
- Easy to understand
- Efficient for categorical queries

Cons:
- Uneven distribution possible
- Manual partition management

Use Case: Geographic data, categories


5. COMPOSITE PARTITIONING
--------------------------
Combination of strategies: year/month/day/region

Pros:
- Maximum flexibility
- Optimized for multiple query patterns
- Balance load distribution

Cons:
- More complex
- More partitions to manage

Use Case: Large-scale data warehouses

BEST PRACTICES:
- Partition on columns used in WHERE clauses
- Avoid too many partitions (< 10,000)
- Consider cardinality of partition key
- Monitor partition sizes
- Document partitioning strategy
"""

print(partitioning_strategies)

# =============================================================================
# SECTION 5: Data Quality Framework
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 5: Data Quality Framework")
print("=" * 80)

print("\n5.1 DATA QUALITY DIMENSIONS")
print("-" * 80)

class DataQualityChecker:
    """
    Comprehensive data quality validation framework.
    """
    
    def __init__(self, dataset_name: str):
        self.dataset_name = dataset_name
        self.checks_passed = []
        self.checks_failed = []
    
    def check_completeness(self, data: List[Dict], required_fields: List[str]) -> bool:
        """Check if all required fields are present and non-null."""
        print("\n[COMPLETENESS CHECK]")
        
        for record in data:
            for field in required_fields:
                if field not in record or record[field] is None:
                    self.checks_failed.append(
                        f"Missing or null field '{field}' in record {record.get('id', 'unknown')}"
                    )
                    print(f"❌ Failed")
                    return False
        
        self.checks_passed.append("Completeness check")
        print("✓ Passed")
        return True
    
    def check_uniqueness(self, data: List[Dict], key_field: str) -> bool:
        """Check if key field values are unique."""
        print("\n[UNIQUENESS CHECK]")
        
        keys = [record[key_field] for record in data if key_field in record]
        if len(keys) != len(set(keys)):
            self.checks_failed.append(f"Duplicate values found in '{key_field}'")
            print(f"❌ Failed")
            return False
        
        self.checks_passed.append("Uniqueness check")
        print("✓ Passed")
        return True
    
    def check_validity(self, data: List[Dict], field: str, valid_range: tuple) -> bool:
        """Check if values are within valid range."""
        print(f"\n[VALIDITY CHECK] {field} in range {valid_range}")
        
        min_val, max_val = valid_range
        for record in data:
            if field in record:
                value = record[field]
                if not (min_val <= value <= max_val):
                    self.checks_failed.append(
                        f"Value {value} out of range {valid_range} for field '{field}'"
                    )
                    print(f"❌ Failed")
                    return False
        
        self.checks_passed.append(f"Validity check for {field}")
        print("✓ Passed")
        return True
    
    def check_consistency(self, data: List[Dict], rule: str, check_func: callable) -> bool:
        """Check custom consistency rules."""
        print(f"\n[CONSISTENCY CHECK] {rule}")
        
        for record in data:
            if not check_func(record):
                self.checks_failed.append(f"Consistency rule failed: {rule}")
                print(f"❌ Failed")
                return False
        
        self.checks_passed.append(f"Consistency check: {rule}")
        print("✓ Passed")
        return True
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate data quality report."""
        total_checks = len(self.checks_passed) + len(self.checks_failed)
        pass_rate = len(self.checks_passed) / total_checks * 100 if total_checks > 0 else 0
        
        report = {
            'dataset': self.dataset_name,
            'timestamp': datetime.now().isoformat(),
            'total_checks': total_checks,
            'checks_passed': len(self.checks_passed),
            'checks_failed': len(self.checks_failed),
            'pass_rate': f"{pass_rate:.2f}%",
            'passed_checks': self.checks_passed,
            'failed_checks': self.checks_failed
        }
        
        return report

# Example usage
print("\n\nExample: Data Quality Validation")
print("-" * 60)

sample_data = [
    {'id': 1, 'value': 100, 'status': 'active'},
    {'id': 2, 'value': 200, 'status': 'active'},
    {'id': 3, 'value': 150, 'status': 'inactive'}
]

dq_checker = DataQualityChecker('sales_data')

# Run checks
dq_checker.check_completeness(sample_data, ['id', 'value', 'status'])
dq_checker.check_uniqueness(sample_data, 'id')
dq_checker.check_validity(sample_data, 'value', (0, 1000))
dq_checker.check_consistency(
    sample_data,
    "value must be positive",
    lambda r: r.get('value', 0) > 0
)

# Generate report
report = dq_checker.generate_report()
print("\n\nDATA QUALITY REPORT")
print("=" * 60)
print(json.dumps(report, indent=2))

# =============================================================================
# SECTION 6: Best Practices Summary
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 6: Best Practices Summary")
print("=" * 80)

best_practices = """
1. ARCHITECTURE DESIGN
----------------------
✓ Design for failure - assume components will fail
✓ Implement retry logic with exponential backoff
✓ Use circuit breakers for external dependencies
✓ Monitor everything - metrics, logs, traces
✓ Document architecture decisions (ADRs)

2. DATA PIPELINE DEVELOPMENT
-----------------------------
✓ Make pipelines idempotent (can run multiple times safely)
✓ Implement data validation at each stage
✓ Use checkpointing for long-running processes
✓ Log pipeline metadata (start time, end time, record counts)
✓ Version your pipeline code and configurations

3. DATA STORAGE
---------------
✓ Use appropriate storage for use case (lake vs warehouse)
✓ Implement data lifecycle policies (archival, deletion)
✓ Partition data for query performance
✓ Compress data (Parquet, ORC for analytics)
✓ Encrypt sensitive data at rest and in transit

4. PERFORMANCE OPTIMIZATION
----------------------------
✓ Use columnar formats for analytical queries
✓ Implement data caching where appropriate
✓ Optimize partition strategy
✓ Use predicate pushdown in queries
✓ Monitor and optimize resource usage

5. SECURITY & COMPLIANCE
------------------------
✓ Implement least-privilege access control
✓ Audit all data access
✓ Mask/encrypt PII (Personally Identifiable Information)
✓ Comply with data regulations (GDPR, CCPA, HIPAA)
✓ Regular security audits

6. MONITORING & ALERTING
------------------------
✓ Set up pipeline health dashboards
✓ Alert on failures and SLA breaches
✓ Track data quality metrics over time
✓ Monitor costs and optimize spending
✓ Implement on-call rotation for critical pipelines

7. DISASTER RECOVERY
--------------------
✓ Regular backups of critical data
✓ Test restore procedures
✓ Document runbooks for common failures
✓ Implement failover mechanisms
✓ Multi-region deployment for critical systems
"""

print(best_practices)

# =============================================================================
# EXERCISES
# =============================================================================
print("\n" + "=" * 80)
print("EXERCISES - Test Your Knowledge")
print("=" * 80)

exercises = """
EXERCISE 1: Design a Data Pipeline
-----------------------------------
Design a complete data pipeline for the following scenario:
- Source: Multiple PostgreSQL databases (100+ tables)
- Requirement: Daily incremental sync to data lake
- Target: Parquet files in S3, organized by database/table/date
- Additional: Must track data lineage and quality metrics

Tasks:
a) Draw architecture diagram (components, data flow)
b) Define extraction strategy (full vs incremental)
c) Design partitioning strategy
d) Plan data quality checks
e) Identify monitoring metrics

EXERCISE 2: Partitioning Strategy
----------------------------------
You have a table with 10 billion rows, columns include:
- user_id (high cardinality)
- event_timestamp (datetime)
- event_type (50 unique values)
- region (5 regions)

Design a partitioning strategy that optimizes for:
a) Queries filtering by date range
b) Queries filtering by region
c) Analytics on specific event types
d) User-level aggregations

EXERCISE 3: Data Quality Framework
-----------------------------------
Implement a data quality framework that:
a) Validates schema compliance
b) Checks for data freshness (max age 24 hours)
c) Detects anomalies (sudden drops/spikes)
d) Monitors null percentages
e) Generates daily quality reports

EXERCISE 4: Pipeline Optimization
----------------------------------
A daily batch pipeline processes 500GB of data and takes 4 hours.
Requirement: Reduce to 1 hour.

Analyze and optimize:
a) Identify bottlenecks
b) Propose parallelization strategy
c) Suggest data format optimizations
d) Recommend infrastructure changes

EXERCISE 5: Cloud Architecture Design
--------------------------------------
Design a complete cloud data platform for:
- Real-time event streaming (1M events/sec)
- Batch processing (daily jobs on historical data)
- Interactive analytics (BI tools, dashboards)
- ML model training and serving

Include:
a) Storage layer (lake, warehouse)
b) Processing layer (batch, stream)
c) Serving layer (APIs, dashboards)
d) Monitoring and governance
"""

print(exercises)

print("\n" + "=" * 80)
print("END OF LESSON 3")
print("=" * 80)
print("\nNext: Lesson 4 - Performance Optimization")
