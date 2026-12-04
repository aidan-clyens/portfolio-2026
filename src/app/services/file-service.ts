import { Injectable, Signal  } from '@angular/core';
import { httpResource, HttpResourceRef } from '@angular/common/http';

@Injectable({ providedIn: 'root' })
export class FileService {

  readFile(path: Signal<string>): HttpResourceRef<string> {
    return httpResource.text(() => path(), { defaultValue: '' });
  }

}
