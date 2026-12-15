function problema_12_37()
  % Problema 12.37 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 12 kW con fp 0.6 en adelanto.
  % IL = |S|/(sqrt(3) VL); ZL = Vp/IL con ángulo -acos(0.6).
  il = 12e3 / 0.6 / (sqrt(3) * 208);
  printf('IL = %.6g A\n', il);
  imprimir_fasor('ZL', fasor(208 / sqrt(3) / il, -acos(0.6) * 180 / pi), 'Ω');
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
