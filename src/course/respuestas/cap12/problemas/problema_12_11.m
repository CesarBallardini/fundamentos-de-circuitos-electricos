function problema_12_11()
  % Problema 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.4): estrella de 120 V con una delta de 2 − j3 Ω.
  % Vab = sqrt(3) 120 a 30°; IAB = Vab/Zp; Ia = IAB - ICA.
  vab = 120 * fasor(sqrt(3), 30);
  iab = vab / (2 - 3j);
  ia = iab - iab * fasor(1, 120);             % Ia = IAB - ICA
  printf('VL = %.6g V\n', abs(vab));
  printf('IL = %.6g A\n', abs(ia));
  imprimir_fasor('Vab', vab, 'V');
  imprimir_fasor('IAB', iab, 'A');
  imprimir_fasor('Ia', ia, 'A');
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
