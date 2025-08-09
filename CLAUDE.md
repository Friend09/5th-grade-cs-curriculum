# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a comprehensive 5th grade computer science curriculum designed for ages 10-11. It's a 52-week progressive learning program that takes students from basic computer literacy through Python programming to AI concepts. The curriculum emphasizes hands-on, project-based learning with a focus on creativity and practical applications.

## Repository Structure

The curriculum is organized into 8 sequential modules:

1. **01-computer-fundamentals/** - Digital literacy and computational thinking (Weeks 1-4)
2. **02-scratch-programming/** - Visual programming with Scratch (Weeks 5-12)
3. **03-python-basics/** - Introduction to Python programming (Weeks 13-24)
4. **04-web-development/** - Basic HTML/CSS and Flask (Weeks 25-28)
5. **05-ai-ml-concepts/** - AI literacy and machine learning basics (Weeks 29-36)
6. **06-advanced-projects/** - Portfolio development and integration (Weeks 37-44)
7. **07-career-exploration/** - CS careers and next steps (Weeks 45-48)
8. **08-ongoing-practice/** - Reinforcement and mastery (Weeks 49-52)

Key directories:

- `modules/` - Weekly lesson plans and activities for each module
- `projects/` - Hands-on coding projects organized by language/platform
- `resources/` - Learning materials, visual guides, and reference documents
- `assessments/` - Rubrics, checklists, and portfolio guidelines
- `parent-guide/` - Support materials for non-technical parents
- `setup/` - Software installation and configuration guides

## Development Environment

This curriculum is designed for macOS (Mac mini) but can be adapted for other systems. The target software stack includes:

- **Scratch 3.0** - Visual programming environment
- **Python 3.x** - Primary text-based programming language
- **VS Code** - Code editor with Python extensions
- **Web browsers** - For web development and online tools
- **Machine Learning for Kids** - Age-appropriate AI learning platform

## Python Project Standards

When working with Python projects in this repository:

- Always include comprehensive docstrings explaining the educational purpose
- Use age-appropriate variable names and comments
- Include learning objectives at the top of each file
- Provide extension challenges for advanced students
- Follow the example pattern from `projects/python/number_guessing_game.py`
- Structure functions to be easily understandable by 10-11 year olds
- Include input validation and error handling as learning examples

## Educational Philosophy

The curriculum follows these principles:

- **Progressive complexity** - Building from visual to text-based programming
- **Project-based learning** - Every concept reinforced through practical projects
- **Age-appropriate content** - Designed specifically for 5th grade cognitive level
- **Parent involvement** - Extensive support for non-technical parents
- **Real-world connections** - Linking concepts to everyday technology

## File Naming Conventions

- Module directories: `01-module-name/` (zero-padded numbers)
- Project files: descriptive names with underscores (e.g., `number_guessing_game.py`)
- Resource files: clear, descriptive names indicating content type
- Assessment files: include grade level and module reference

## Working with Curriculum Content

When modifying or adding to the curriculum:

1. Maintain the progressive learning structure
2. Ensure age-appropriate language and complexity
3. Include clear learning objectives for new content
4. Provide multiple difficulty levels where possible
5. Connect new concepts to previously learned material
6. Include both guided practice and creative exploration opportunities

## Assessment and Progress Tracking

The curriculum uses competency-based assessment with 4 levels:

- Level 1: Basic understanding with significant support
- Level 2: Some understanding with minimal support
- Level 3: Good understanding demonstrated independently
- Level 4: Thorough understanding with ability to teach others

## No Build/Test Commands

This is a curriculum repository focused on educational content and standalone Python scripts. There are no package managers (npm, pip requirements) or automated build/test processes. Python scripts are designed to run independently with standard Python 3.x installations.

## Target Audience

Primary: 5th grade students (ages 10-11) learning computer science fundamentals
Secondary: Parents and educators supporting student learning
