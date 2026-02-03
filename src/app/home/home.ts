import { Component } from '@angular/core';
import { Projects } from '../projects/projects';

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export class Home {

}
