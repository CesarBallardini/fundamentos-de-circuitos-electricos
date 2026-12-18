function problema_12_27()
  % Problema 12.27 (Alexander y Sadiku, 3.ª ed., sección 12.6): tensión de línea en una estrella desde una delta.
  % VAN = Van (6 + j4)/(8 + j5); VAB = sqrt(3) VAN a 30°.
  van = 208 / fasor(sqrt(3), 30);
  v_carga = van / ((2 + 1j) + (6 + 4j)) * (6 + 4j);   % VAN
  printf('VL carga = %.6g V\n', sqrt(3) * abs(v_carga));
  imprimir_fasor('VAB', v_carga * fasor(sqrt(3), 30), 'V');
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
