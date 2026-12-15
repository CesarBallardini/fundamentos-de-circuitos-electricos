function problema_9_53()
  % Problema 9.53 (Alexander y Sadiku, 3.ª ed., sección 9.5): corriente de una fuente con análisis nodal.
  % Nodal en b, c y d con la fuente pasada a Norton; Io = (Vs - Vb)/2.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Vs = fasor(60, -30);
  yc = 1 / -2j; yl = 1 / 6j;   % admitancias de -j2 Ω y j6 Ω
  Y = [1/2 + yc + 1/4, -yc,           -1/4;
       -yc,            yc + yl + 1/8, -yl;
       -1/4,           -yl,           1/4 + yl + 1/10];
  v = Y \ [Vs / 2; 0; 0];   % [Vb; Vc; Vd]
  imprimir_fasor('Io', (Vs - v(1)) / 2, ' A');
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
