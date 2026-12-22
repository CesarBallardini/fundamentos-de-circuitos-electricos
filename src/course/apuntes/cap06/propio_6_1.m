function propio_6_1()
  % Ejemplo propio 6.1 (apuntes del capítulo 6, sección 6.2): una unidad de un banco de capacitores a 50 Hz.
  % 5 µF entre fase y neutro de 13.2 kV, 50 Hz: q, i, w y p de una sola unidad.
  % Resultado de los apuntes: 53.9 mC; Im = 16.93 A (11.97 A eficaces); 290.4 J (media 145.2 J); 91.23 kW.
  C = 5e-6;                             % F
  Vm = 13.2e3 / sqrt(3) * sqrt(2);      % V, pico de la tensión de fase
  omega = 2 * pi * 50;                  % rad/s
  Im = omega * C * Vm;                  % A
  W = 0.5 * C * Vm^2;                   % J
  % Verificación: C por la derivada numérica de v en un ciclo.
  t = linspace(0, 0.02, 20001);
  i = C * gradient(Vm * cos(omega * t), t);
  printf('Vm = %.6g kV\n', Vm / 1e3);
  printf('q máx = %.6g mC\n', C * Vm * 1e3);
  printf('Im = %.6g A\n', Im);
  printf('I ef = %.6g A\n', Im / sqrt(2));
  printf('W máx = %.6g J\n', W);
  printf('W media = %.6g J\n', W / 2);
  printf('p máx = %.6g kW\n', omega * W / 1e3);
  printf('Im por derivada numérica = %.6g A\n', max(abs(i)));
end
