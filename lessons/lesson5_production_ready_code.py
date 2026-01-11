"""
LESSON 5: PRODUCTION-READY CODE
Writing maintainable, testable data engineering solutions

TRM Cloudata - Data Engineering Training
Target Audience: Mid to Senior Data Engineers
"""

import logging
from typing import List, Dict, Any, Optional, Union
from dataclasses import dataclass
from enum import Enum
import json
from datetime import datetime
from pathlib import Path

print("=" * 80)
print("LESSON 5: PRODUCTION-READY CODE")
print("=" * 80)

# =============================================================================
# SECTION 1: Code Organization and Structure
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 1: Code Organization and Structure")
print("=" * 80)

print("\n1.1 PROJECT STRUCTURE")
print("-" * 80)

project_structure = """
data_pipeline_project/
├── src/
│   ├── __init__.py
│   ├── extractors/          # Data extraction logic
│   │   ├── __init__.py
│   │   ├── database.py
│   │   └── api.py
│   ├── transformers/        # Data transformation logic
│   │   ├── __init__.py
│   │   ├── cleaner.py
│   │   └── aggregator.py
│   ├── loaders/             # Data loading logic
│   │   ├── __init__.py
│   │   ├── warehouse.py
│   │   └── storage.py
│   ├── models/              # Data models/schemas
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── utils/               # Utility functions
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   ├── config.py
│   │   └── validators.py
│   └── pipeline.py          # Main pipeline orchestration
├── tests/
│   ├── __init__.py
│   ├── test_extractors.py
│   ├── test_transformers.py
│   └── test_loaders.py
├── config/
│   ├── dev.yaml
│   ├── staging.yaml
│   └── prod.yaml
├── docs/
│   ├── architecture.md
│   ├── api_reference.md
│   └── runbook.md
├── scripts/
│   ├── deploy.sh
│   └── run_pipeline.py
├── requirements.txt
├── setup.py
├── .gitignore
├── README.md
└── Dockerfile

Best Practices:
- Separate concerns (extraction, transformation, loading)
- Keep configuration separate from code
- Include comprehensive tests
- Document architecture decisions
- Use consistent naming conventions
"""

print(project_structure)

# =============================================================================
# SECTION 2: Logging and Monitoring
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 2: Logging and Monitoring")
print("=" * 80)

print("\n2.1 STRUCTURED LOGGING")
print("-" * 80)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class PipelineLogger:
    """Structured logger for data pipelines."""
    
    def __init__(self, pipeline_name: str):
        self.logger = logging.getLogger(pipeline_name)
        self.pipeline_name = pipeline_name
    
    def log_start(self, stage: str, metadata: Dict[str, Any] = None):
        """Log the start of a pipeline stage."""
        log_data = {
            'pipeline': self.pipeline_name,
            'stage': stage,
            'status': 'started',
            'timestamp': datetime.now().isoformat(),
            'metadata': metadata or {}
        }
        self.logger.info(json.dumps(log_data))
    
    def log_success(self, stage: str, metrics: Dict[str, Any] = None):
        """Log successful completion of a stage."""
        log_data = {
            'pipeline': self.pipeline_name,
            'stage': stage,
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'metrics': metrics or {}
        }
        self.logger.info(json.dumps(log_data))
    
    def log_error(self, stage: str, error: Exception, context: Dict[str, Any] = None):
        """Log an error with context."""
        log_data = {
            'pipeline': self.pipeline_name,
            'stage': stage,
            'status': 'error',
            'timestamp': datetime.now().isoformat(),
            'error_type': type(error).__name__,
            'error_message': str(error),
            'context': context or {}
        }
        self.logger.error(json.dumps(log_data))
    
    def log_metric(self, metric_name: str, value: Union[int, float], unit: str = None):
        """Log a metric."""
        log_data = {
            'pipeline': self.pipeline_name,
            'metric_name': metric_name,
            'value': value,
            'unit': unit,
            'timestamp': datetime.now().isoformat()
        }
        self.logger.info(json.dumps(log_data))

# Example usage
logger = PipelineLogger('sales_pipeline')
logger.log_start('extraction', {'source': 'postgresql', 'table': 'sales'})
logger.log_metric('records_extracted', 10000, 'count')
logger.log_success('extraction', {'duration_seconds': 45.2})

# =============================================================================
# SECTION 3: Error Handling and Resilience
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 3: Error Handling and Resilience")
print("=" * 80)

print("\n3.1 CUSTOM EXCEPTIONS")
print("-" * 80)

class DataPipelineException(Exception):
    """Base exception for data pipeline errors."""
    pass

class ExtractionError(DataPipelineException):
    """Raised when data extraction fails."""
    pass

class ValidationError(DataPipelineException):
    """Raised when data validation fails."""
    pass

class TransformationError(DataPipelineException):
    """Raised when data transformation fails."""
    pass

class LoadError(DataPipelineException):
    """Raised when data loading fails."""
    pass

print("Custom exception hierarchy defined:")
print("- DataPipelineException (base)")
print("  - ExtractionError")
print("  - ValidationError")
print("  - TransformationError")
print("  - LoadError")

# 3.2 Retry Logic
print("\n\n3.2 RETRY LOGIC WITH EXPONENTIAL BACKOFF")
print("-" * 80)

import time
from functools import wraps

def retry_with_backoff(max_retries: int = 3, initial_delay: float = 1.0, 
                       backoff_factor: float = 2.0, 
                       exceptions: tuple = (Exception,)):
    """
    Decorator to retry function with exponential backoff.
    
    Args:
        max_retries: Maximum number of retry attempts
        initial_delay: Initial delay in seconds
        backoff_factor: Multiplier for delay after each retry
        exceptions: Tuple of exceptions to catch and retry
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            delay = initial_delay
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_retries:
                        print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
                        time.sleep(delay)
                        delay *= backoff_factor
                    else:
                        print(f"All {max_retries} retries failed.")
                        raise last_exception
            
        return wrapper
    return decorator

# Example usage
@retry_with_backoff(max_retries=3, initial_delay=1.0, exceptions=(ConnectionError,))
def fetch_data_from_api(url: str) -> Dict:
    """Fetch data from API with retry logic."""
    # Simulated API call
    print(f"Fetching data from {url}")
    return {'status': 'success', 'data': []}

# Demonstrate retry (won't actually retry in this example since there's no error)
result = fetch_data_from_api('https://api.example.com/data')
print(f"Result: {result}")

# =============================================================================
# SECTION 4: Configuration Management
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 4: Configuration Management")
print("=" * 80)

print("\n4.1 CONFIGURATION CLASS")
print("-" * 80)

@dataclass
class DatabaseConfig:
    """Database connection configuration."""
    host: str
    port: int
    database: str
    username: str
    password: str
    pool_size: int = 5
    timeout: int = 30
    
    def to_connection_string(self) -> str:
        """Generate connection string."""
        return f"postgresql://{self.username}@{self.host}:{self.port}/{self.database}"

@dataclass
class PipelineConfig:
    """Pipeline configuration."""
    pipeline_name: str
    environment: str
    batch_size: int
    enable_monitoring: bool
    retry_attempts: int
    databases: Dict[str, DatabaseConfig]
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'PipelineConfig':
        """Create config from dictionary."""
        databases = {
            name: DatabaseConfig(**db_config)
            for name, db_config in config_dict.get('databases', {}).items()
        }
        return cls(
            pipeline_name=config_dict['pipeline_name'],
            environment=config_dict['environment'],
            batch_size=config_dict.get('batch_size', 1000),
            enable_monitoring=config_dict.get('enable_monitoring', True),
            retry_attempts=config_dict.get('retry_attempts', 3),
            databases=databases
        )

# Example configuration
config_dict = {
    'pipeline_name': 'sales_etl',
    'environment': 'production',
    'batch_size': 5000,
    'enable_monitoring': True,
    'retry_attempts': 3,
    'databases': {
        'source': {
            'host': 'source-db.example.com',
            'port': 5432,
            'database': 'sales',
            'username': 'etl_user',
            'password': '***',
            'pool_size': 10
        },
        'target': {
            'host': 'warehouse.example.com',
            'port': 5432,
            'database': 'analytics',
            'username': 'loader',
            'password': '***'
        }
    }
}

config = PipelineConfig.from_dict(config_dict)
print(f"Pipeline: {config.pipeline_name}")
print(f"Environment: {config.environment}")
print(f"Batch size: {config.batch_size}")
print(f"Source DB: {config.databases['source'].to_connection_string()}")

# =============================================================================
# SECTION 5: Data Validation and Quality Checks
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 5: Data Validation and Quality Checks")
print("=" * 80)

print("\n5.1 DATA VALIDATION FRAMEWORK")
print("-" * 80)

from typing import Callable

class DataValidator:
    """Framework for data validation."""
    
    def __init__(self, name: str):
        self.name = name
        self.validations: List[Dict[str, Any]] = []
        self.results: List[Dict[str, Any]] = []
    
    def add_validation(self, description: str, check_func: Callable, 
                      severity: str = 'error'):
        """Add a validation check."""
        self.validations.append({
            'description': description,
            'check_func': check_func,
            'severity': severity
        })
    
    def validate(self, data: Any) -> bool:
        """Run all validations."""
        all_passed = True
        
        for validation in self.validations:
            try:
                passed = validation['check_func'](data)
                result = {
                    'description': validation['description'],
                    'passed': passed,
                    'severity': validation['severity'],
                    'timestamp': datetime.now().isoformat()
                }
                
                if not passed and validation['severity'] == 'error':
                    all_passed = False
                
                self.results.append(result)
                
                status = "✓ PASS" if passed else "✗ FAIL"
                print(f"{status} - {validation['description']}")
                
            except Exception as e:
                self.results.append({
                    'description': validation['description'],
                    'passed': False,
                    'error': str(e),
                    'severity': 'error',
                    'timestamp': datetime.now().isoformat()
                })
                all_passed = False
                print(f"✗ ERROR - {validation['description']}: {e}")
        
        return all_passed
    
    def get_report(self) -> Dict[str, Any]:
        """Generate validation report."""
        passed = sum(1 for r in self.results if r['passed'])
        failed = len(self.results) - passed
        
        return {
            'validator': self.name,
            'total_checks': len(self.results),
            'passed': passed,
            'failed': failed,
            'pass_rate': f"{(passed/len(self.results)*100):.2f}%" if self.results else "N/A",
            'results': self.results,
            'timestamp': datetime.now().isoformat()
        }

# Example usage
import pandas as pd
import numpy as np

# Create sample data
df = pd.DataFrame({
    'id': range(1, 101),
    'value': np.random.randint(0, 1000, 100),
    'category': np.random.choice(['A', 'B', 'C'], 100),
    'date': pd.date_range('2026-01-01', periods=100)
})

# Create validator
validator = DataValidator('sales_data_validator')

# Add validation rules
validator.add_validation(
    "No null values in ID column",
    lambda data: data['id'].isnull().sum() == 0
)

validator.add_validation(
    "Values are positive",
    lambda data: (data['value'] >= 0).all()
)

validator.add_validation(
    "Category values are valid",
    lambda data: data['category'].isin(['A', 'B', 'C']).all()
)

validator.add_validation(
    "No duplicate IDs",
    lambda data: data['id'].duplicated().sum() == 0
)

validator.add_validation(
    "Date range is reasonable (warning)",
    lambda data: (data['date'] >= '2020-01-01').all(),
    severity='warning'
)

# Run validations
print("\nRunning validations...")
is_valid = validator.validate(df)

# Get report
report = validator.get_report()
print(f"\n\nValidation Report:")
print(f"Total checks: {report['total_checks']}")
print(f"Passed: {report['passed']}")
print(f"Failed: {report['failed']}")
print(f"Pass rate: {report['pass_rate']}")

# =============================================================================
# SECTION 6: Testing Data Pipelines
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 6: Testing Data Pipelines")
print("=" * 80)

print("\n6.1 UNIT TESTING")
print("-" * 80)

unit_test_example = """
# tests/test_transformers.py
import pytest
import pandas as pd
from src.transformers.cleaner import DataCleaner

class TestDataCleaner:
    
    @pytest.fixture
    def sample_data(self):
        \"\"\"Create sample data for testing.\"\"\"
        return pd.DataFrame({
            'id': [1, 2, 3, None, 5],
            'value': [10, 20, None, 40, 50],
            'category': ['A', 'B', 'C', 'A', None]
        })
    
    def test_remove_nulls(self, sample_data):
        \"\"\"Test null removal.\"\"\"
        cleaner = DataCleaner()
        result = cleaner.remove_nulls(sample_data)
        
        assert result.isnull().sum().sum() == 0
        assert len(result) < len(sample_data)
    
    def test_fill_missing_values(self, sample_data):
        \"\"\"Test missing value filling.\"\"\"
        cleaner = DataCleaner()
        result = cleaner.fill_missing(
            sample_data, 
            strategy={'value': 'mean', 'category': 'mode'}
        )
        
        assert result['value'].isnull().sum() == 0
        assert result['category'].isnull().sum() == 0
    
    def test_remove_duplicates(self):
        \"\"\"Test duplicate removal.\"\"\"
        data = pd.DataFrame({
            'id': [1, 1, 2, 3],
            'value': [10, 10, 20, 30]
        })
        
        cleaner = DataCleaner()
        result = cleaner.remove_duplicates(data, subset=['id'])
        
        assert len(result) == 3
        assert result['id'].duplicated().sum() == 0
    
    @pytest.mark.parametrize('input_value,expected', [
        (100, True),
        (-10, False),
        (0, True),
        (1000000, True)
    ])
    def test_validate_value_range(self, input_value, expected):
        \"\"\"Test value range validation.\"\"\"
        cleaner = DataCleaner()
        result = cleaner.validate_value(input_value, min_val=0)
        assert result == expected

# Run tests:
# pytest tests/ -v --cov=src --cov-report=html
"""

print(unit_test_example)

# 6.2 Integration Testing
print("\n\n6.2 INTEGRATION TESTING")
print("-" * 80)

integration_test_example = """
# tests/test_integration.py
import pytest
from src.pipeline import DataPipeline
from src.extractors.database import DatabaseExtractor
from src.transformers.aggregator import DataAggregator
from src.loaders.storage import StorageLoader

class TestDataPipelineIntegration:
    
    @pytest.fixture
    def test_config(self):
        \"\"\"Test configuration.\"\"\"
        return {
            'source': {
                'type': 'postgresql',
                'connection': 'test_db'
            },
            'target': {
                'type': 's3',
                'bucket': 'test-bucket'
            },
            'batch_size': 1000
        }
    
    def test_end_to_end_pipeline(self, test_config):
        \"\"\"Test complete pipeline execution.\"\"\"
        # Setup
        pipeline = DataPipeline(test_config)
        
        # Execute
        result = pipeline.run()
        
        # Assert
        assert result['status'] == 'success'
        assert result['records_processed'] > 0
        assert result['errors'] == []
    
    def test_pipeline_with_bad_data(self, test_config):
        \"\"\"Test pipeline handles bad data gracefully.\"\"\"
        pipeline = DataPipeline(test_config)
        
        # Inject bad data
        pipeline.extractor.inject_error()
        
        # Execute and expect specific exception
        with pytest.raises(ValidationError):
            pipeline.run()
    
    def test_pipeline_idempotency(self, test_config):
        \"\"\"Test pipeline can run multiple times safely.\"\"\"
        pipeline = DataPipeline(test_config)
        
        # Run twice
        result1 = pipeline.run()
        result2 = pipeline.run()
        
        # Results should be identical
        assert result1['records_processed'] == result2['records_processed']
"""

print(integration_test_example)

# =============================================================================
# SECTION 7: Code Documentation
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 7: Code Documentation")
print("=" * 80)

print("\n7.1 DOCSTRING EXAMPLES")
print("-" * 80)

def process_sales_data(
    data: pd.DataFrame,
    date_column: str = 'date',
    aggregate_by: List[str] = None,
    include_totals: bool = True
) -> pd.DataFrame:
    """
    Process sales data with aggregations and calculations.
    
    This function performs the following operations:
    1. Validates input data structure
    2. Aggregates data by specified columns
    3. Calculates derived metrics (totals, averages)
    4. Returns processed DataFrame
    
    Args:
        data: Input DataFrame containing sales records
        date_column: Name of the date column for time-based operations
        aggregate_by: List of columns to group by. If None, no grouping
        include_totals: Whether to include row totals in output
    
    Returns:
        Processed DataFrame with aggregations and calculated fields
    
    Raises:
        ValidationError: If required columns are missing
        ValueError: If date_column is not datetime type
    
    Example:
        >>> df = pd.DataFrame({
        ...     'date': ['2026-01-01', '2026-01-02'],
        ...     'product': ['A', 'B'],
        ...     'sales': [100, 200]
        ... })
        >>> result = process_sales_data(df, aggregate_by=['product'])
        >>> print(result)
        
    Note:
        - Data must contain at least: date, product, sales columns
        - Dates will be converted to datetime if not already
        - NULL values in aggregate columns will be excluded
    
    See Also:
        - calculate_metrics(): For additional metric calculations
        - validate_sales_data(): For data validation before processing
    """
    # Implementation would go here
    pass

print("Example of comprehensive docstring:")
print(process_sales_data.__doc__)

# =============================================================================
# SECTION 8: Best Practices Summary
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 8: Best Practices Summary")
print("=" * 80)

best_practices = """
1. CODE ORGANIZATION
--------------------
✓ Use clear project structure
✓ Separate concerns (extract, transform, load)
✓ Keep configuration separate from code
✓ Use meaningful module and function names
✓ Follow PEP 8 style guide

2. ERROR HANDLING
-----------------
✓ Create custom exception hierarchy
✓ Implement retry logic with backoff
✓ Log errors with context
✓ Fail gracefully with meaningful messages
✓ Handle edge cases explicitly

3. LOGGING & MONITORING
-----------------------
✓ Use structured logging (JSON format)
✓ Log at appropriate levels (DEBUG, INFO, ERROR)
✓ Include context in logs (IDs, timestamps)
✓ Track metrics (records processed, duration)
✓ Set up alerts for critical failures

4. CONFIGURATION
----------------
✓ Use environment-specific config files
✓ Never hardcode credentials
✓ Use environment variables for secrets
✓ Validate configuration on startup
✓ Document all config parameters

5. DATA VALIDATION
------------------
✓ Validate at every stage (extract, transform, load)
✓ Check schema compliance
✓ Verify data quality metrics
✓ Log validation failures
✓ Define acceptable thresholds

6. TESTING
----------
✓ Write unit tests for all functions
✓ Test edge cases and error conditions
✓ Use integration tests for workflows
✓ Aim for >80% code coverage
✓ Use fixtures for test data
✓ Mock external dependencies

7. DOCUMENTATION
----------------
✓ Write comprehensive docstrings
✓ Document architecture decisions
✓ Maintain runbooks for operations
✓ Create API documentation
✓ Keep README up to date

8. CODE QUALITY
---------------
✓ Use type hints for clarity
✓ Keep functions small and focused
✓ Avoid magic numbers
✓ Use descriptive variable names
✓ Refactor duplicate code
✓ Review code before merging

9. SECURITY
-----------
✓ Never commit secrets to version control
✓ Use secure credential management
✓ Validate and sanitize inputs
✓ Implement least-privilege access
✓ Encrypt sensitive data

10. DEPLOYMENT
--------------
✓ Use CI/CD pipelines
✓ Automate deployment process
✓ Version your releases
✓ Have rollback procedures
✓ Test in staging before production
"""

print(best_practices)

# =============================================================================
# EXERCISES
# =============================================================================
print("\n" + "=" * 80)
print("EXERCISES - Test Your Knowledge")
print("=" * 80)

exercises = """
EXERCISE 1: Build a Production Pipeline
----------------------------------------
Create a complete production-ready data pipeline that:
a) Extracts data from PostgreSQL
b) Transforms and validates data
c) Loads to S3 in Parquet format
d) Includes proper logging
e) Has retry logic
f) Handles errors gracefully

Requirements:
- Type hints on all functions
- Comprehensive docstrings
- Unit tests with >80% coverage
- Integration tests
- Configuration management
- Structured logging

EXERCISE 2: Implement Data Quality Framework
---------------------------------------------
Build a data quality framework that:
a) Validates schema compliance
b) Checks data freshness
c) Monitors null percentages
d) Detects anomalies
e) Generates quality reports
f) Sends alerts on failures

Include:
- Custom exceptions
- Configurable thresholds
- Detailed logging
- Report generation

EXERCISE 3: Add Observability
------------------------------
Enhance a pipeline with observability:
a) Add structured logging
b) Track key metrics
c) Implement health checks
d) Create monitoring dashboard
e) Set up alerts

Metrics to track:
- Records processed per minute
- Error rate
- Processing duration
- Data quality scores
- Resource usage

EXERCISE 4: Write Comprehensive Tests
--------------------------------------
For an existing data transformation function:
a) Write unit tests for happy path
b) Test edge cases
c) Test error conditions
d) Mock external dependencies
e) Achieve >90% coverage

Include:
- Parametrized tests
- Fixtures for test data
- Integration tests
- Performance tests

EXERCISE 5: Create Documentation
---------------------------------
Document a data pipeline project:
a) Architecture diagram
b) API reference
c) Deployment guide
d) Runbook for operations
e) Troubleshooting guide

Include:
- System overview
- Data flow diagrams
- Configuration examples
- Common issues and solutions
- Contact information
"""

print(exercises)

print("\n" + "=" * 80)
print("END OF LESSON 5")
print("=" * 80)
print("\nCongratulations! You've completed all TRM Cloudata training lessons!")
