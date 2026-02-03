export interface Project {
  label: string;
  categories: string[];
  content: string;
  link: string;
  visible: boolean;
}

export interface ProjectCategory {
  label: string;
  active: boolean;
}

export const PROJECT_CATEGORIES: ProjectCategory[] = [
  { label: 'All', active: false },
  { label: 'Software', active: false },
  { label: 'Electronics', active: false },
  { label: 'Woodworking', active: false },
  { label: 'Music', active: false },
];

export const PROJECTS: Project[] = [
  {
    label: 'Project A',
    categories: ['Software'],
    content: 'Description of Project A',
    link: "http://example.com/project-a",
    visible: true,
  },
  {
    label: 'Project B',
    categories: ['Software', 'Electronics'],
    content: 'Description of Project B',
    link: "http://example.com/project-b",
    visible: true,
  },
  {
    label: 'Project C',
    categories: ['Woodworking'],
    content: 'Description of Project C',
    link: "http://example.com/project-c",
    visible: true,
  },
  {
    label: 'Project D',
    categories: ['Software', 'Music'],
    content: 'Description of Project D',
    link: "http://example.com/project-d",
    visible: true,
  },
];
