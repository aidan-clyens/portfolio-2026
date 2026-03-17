import { Component } from '@angular/core';
import { Home } from './home/home';
import { Client } from '@notionhq/client';

@Component({
  selector: 'app-root',
  imports: [Home],
  templateUrl: './app.html',
  styleUrls: ['./app.css'],
})
export class App {
  title = 'homes';
  // notion = new Client({ auth: process.env.NOTION_KEY });
}
