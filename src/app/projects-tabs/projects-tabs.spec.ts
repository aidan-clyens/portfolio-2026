import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ProjectsTabs } from './projects-tabs';

describe('ProjectsTabs', () => {
  let component: ProjectsTabs;
  let fixture: ComponentFixture<ProjectsTabs>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ProjectsTabs]
    })
    .compileComponents();

    fixture = TestBed.createComponent(ProjectsTabs);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
