function propio_9_5()
  % Ejemplo propio 9.5 (apuntes del capítulo 9, sección 9.7): una carga con un banco de capacitores en derivación.
  % Datos supuestos: barra de 13.2 kV y 50 Hz; carga de 40 + j30 Ω por fase. Ycarga = 1/(40 + j30); el banco aporta
  % ωC = −Im Ycarga para que la corriente del alimentador quede en fase con la tensión de fase, de amplitud
  % Vm = √2·13.2/√3 kV. Icarga = Vm·Ycarga, Ibanco = Vm·jωC, Ialim = Icarga + Ibanco.
  %
  % Resultado de los apuntes: C = 38.20 µF, Icarga = 215.6∠−36.87° A, Ibanco = 129.3∠90° A, Ialim = 172.4∠0° A;
  % la corriente del alimentador baja un 20 % y sus pérdidas un 36 %.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2 * pi * 50;
  Ycarga = 1 / (40 + 30j);
  C = -imag(Ycarga) / omega;
  Vm = sqrt(2) * 13.2e3 / sqrt(3);
  Icarga = Vm * Ycarga;
  Ibanco = Vm * 1j * omega * C;
  Ialim = Icarga + Ibanco;
  imprimir_fasor('Ycarga', Ycarga, ' S');
  printf('C = %.6g µF\n', C * 1e6);
  printf('Vm = %.6g kV\n', Vm / 1e3);
  imprimir_fasor('Icarga', Icarga, ' A');
  imprimir_fasor('Ibanco', Ibanco, ' A');
  imprimir_fasor('Ialim', Ialim, ' A');
  printf('reducción de la corriente = %.6g %%\n', (1 - abs(Ialim) / abs(Icarga)) * 100);
  printf('reducción de las pérdidas = %.6g %%\n', (1 - (abs(Ialim) / abs(Icarga))^2) * 100);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
