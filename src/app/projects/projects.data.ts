export interface Project {
  label: string;
  categories: string[];
  content: string;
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
    visible: true,
  },
  {
    label: 'Project B',
    categories: ['Software', 'Electronics'],
    content: 'Description of Project B',
    visible: true,
  },
  {
    label: 'Project C',
    categories: ['Woodworking'],
    content: 'Description of Project C',
    visible: true,
  },
  {
    label: 'Project D',
    categories: ['Software', 'Music'],
    content: 'Description of Project D',
    visible: true,
  },
];
