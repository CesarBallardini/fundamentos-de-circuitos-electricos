function problema_12_1()
  % Problema 12.1 (Alexander y Sadiku, 3.ª ed., sección 12.2): tensiones de fase de un generador en estrella.
  % abc: Van = Vab/(sqrt(3) a 30°); acb: Van = Vab/(sqrt(3) a -30°); las otras, giradas.
  vab = fasor(400, 0);
  a = vab / fasor(sqrt(3), 30) * fasor(1, [0 -120 120]);   % abc
  b = vab / fasor(sqrt(3), -30) * fasor(1, [0 120 -120]);  % acb
  imprimir_fasor('a) Van', a(1), 'V');
  imprimir_fasor('a) Vbn', a(2), 'V');
  imprimir_fasor('a) Vcn', a(3), 'V');
  imprimir_fasor('b) Van', b(1), 'V');
  imprimir_fasor('b) Vbn', b(2), 'V');
  imprimir_fasor('b) Vcn', b(3), 'V');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
