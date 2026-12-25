function problema_de_practica_12_4()
  % Problema de práctica 12.4 (Alexander y Sadiku, 3.ª ed., sección 12.5, p. 516): de la corriente de línea a la delta.
  % IAB = Ia/(1 − a), con a = 1∠120°; VAB = IAB ZΔ; comprobación Ia = IAB − ICA.
  % Respuesta del libro: IAB = 13∠65° A, VAB = 281.5∠98.69° V (errata: 281.0∠98.69° V).
  a = fasor(1, 120);
  ia = fasor(22.5, 35);
  zd = 18 + 12j;
  iab = ia / (1 - a);
  imprimir_fasor('IAB', iab, 'A');
  imprimir_fasor('VAB', iab * zd, 'V');
  imprimir_fasor('Ia', iab - iab * a, 'A');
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
