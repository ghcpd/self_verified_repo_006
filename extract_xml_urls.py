import json
import re
from pathlib import Path
from typing import List, Dict
from datetime import datetime


class ServerURLExtractor:
    """Extract and process /server/ paths from sitemap XML files."""
    
    def __init__(self, xml_file: str, output_file: str):
        self.xml_file = Path(xml_file)
        self.output_file = Path(output_file)
        self.server_paths: List[Dict[str, str]] = []
        self.stats = {
            'total_urls': 0,
            'unique_servers': 0,
            'extraction_time': None
        }
    
    def validate_xml_file(self) -> bool:
        """Validate that XML file exists and is readable."""
        if not self.xml_file.exists():
            raise FileNotFoundError(f"XML file not found: {self.xml_file}")
        if not self.xml_file.suffix == '.xml':
            raise ValueError(f"File must be XML format: {self.xml_file}")
        return True
    
    def read_xml_content(self) -> str:
        """Read and return XML file content."""
        with open(self.xml_file, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"📄 Loaded {len(content):,} characters from {self.xml_file.name}")
        return content
    
    def extract_paths(self, content: str) -> List[str]:
        """Extract all /server/ full URLs from XML content."""
        pattern = r'(https://mcp\.so/server/[^<]+)'
        matches = re.findall(pattern, content)
        print(f"🔍 Found {len(matches)} server URLs")
        return matches
    
    def deduplicate_paths(self, paths: List[str]) -> List[str]:
        """Remove duplicate paths while preserving order."""
        seen = set()
        unique = []
        for path in paths:
            if path not in seen:
                seen.add(path)
                unique.append(path)
        
        duplicates = len(paths) - len(unique)
        if duplicates > 0:
            print(f"🔄 Removed {duplicates} duplicate paths")
        return unique
    
    def create_href_objects(self, paths: List[str]) -> List[Dict[str, str]]:
        """Convert paths to href objects."""
        return [{"href": path} for path in paths]
    
    def calculate_statistics(self, paths: List[str]):
        """Calculate extraction statistics."""
        self.stats['total_urls'] = len(paths)
        # Extract server names from paths like /server/excalidraw-mcp/i-tozer
        server_names = set()
        for path in paths:
            parts = path.replace('/server/', '').split('/')
            if parts and parts[0]:
                server_names.add(parts[0])
        
        self.stats['unique_servers'] = len(server_names)
    
    def save_to_json(self, data: List[Dict[str, str]]):
        """Save data to JSON file with metadata."""
        with open(self.output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"💾 Saved {len(data)} entries to {self.output_file.name}")
        
    def display_summary(self, paths: List[str]):
        """Display extraction summary."""
        print("\n" + "="*50)
        print("📊 EXTRACTION SUMMARY")
        print("="*50)
        print(f"Total paths extracted: {len(paths)}")
        print(f"Unique servers: {self.stats['unique_servers']}")
        print(f"Output file: {self.output_file}")
        
        if paths:
            print(f"\n🔹 First 3 examples:")
            for path in paths[:3]:
                print(f"   {path}")
        print("="*50)
    
    def run(self):
        """Execute the complete extraction process."""
        print("🚀 Starting server path extraction...\n")
        start_time = datetime.now()
        
        # Validation
        self.validate_xml_file()
        
        # Extraction pipeline
        content = self.read_xml_content()
        raw_paths = self.extract_paths(content)
        unique_paths = self.deduplicate_paths(raw_paths)
        
        # Processing
        self.calculate_statistics(unique_paths)
        href_objects = self.create_href_objects(unique_paths)
        
        # Output
        self.save_to_json(href_objects)
        
        # Report
        self.stats['extraction_time'] = (datetime.now() - start_time).total_seconds()
        self.display_summary(unique_paths)
        print(f"\n✅ Completed in {self.stats['extraction_time']:.2f} seconds")


def main():
    """Main entry point."""
    xml_file = 'sitemap_projects.xml'
    output_file = 'server_hrefs_from_sitemap.json'
    
    extractor = ServerURLExtractor(xml_file, output_file)
    extractor.run()


if __name__ == "__main__":
    main()

