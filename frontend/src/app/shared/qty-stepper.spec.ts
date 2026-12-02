import { ComponentFixture, TestBed } from '@angular/core/testing';
import { QtyStepper } from './qty-stepper';

describe('QtyStepper - Quantity limits', () => {
  let fixture: ComponentFixture<QtyStepper>;
  let component: QtyStepper;
  let emitSpy: jasmine.Spy;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [QtyStepper],
    });

    fixture = TestBed.createComponent(QtyStepper);
    component = fixture.componentInstance;

    fixture.componentRef.setInput('value', 2);
    fixture.componentRef.setInput('max', 5);

    fixture.detectChanges();

    emitSpy = spyOn(component.valueChange, 'emit');
  });

  it('17 - accepts a valid quantity', () => {
    component.change(3);

    expect(emitSpy).toHaveBeenCalledWith(3);
  });

  it('18 - prevents quantity below one', () => {
    component.change(0);

    expect(emitSpy).toHaveBeenCalledWith(1);
  });

  it('19 - prevents quantity above stock', () => {
    component.change(10);

    expect(emitSpy).toHaveBeenCalledWith(5);
  });

  it('20 - converts fractional quantity to integer', () => {
    component.change(3.8);

    expect(emitSpy).toHaveBeenCalledWith(3);
  });
});
