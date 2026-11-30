import { Component, signal } from '@angular/core';
import { httpResource, HttpResourceRef } from '@angular/common/http';
import { Projects } from '../projects/projects';
import { FileService } from '../file-service';

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export class Home {

  about_me_path = signal('data/aboutme.txt');
  about_me_contents: HttpResourceRef<string> =
    FileService.readFile(this.about_me_path);

}
