function problema_12_47()
  % Problema 12.47 (Alexander y Sadiku, 3.ª ed., sección 12.7): tres cargas en paralelo a 13.8 kV.
  % S = suma de las potencias complejas; IL = |S|/(sqrt(3) VL); fp = P/|S|.
  s = 250e3 * fasor(1, acos(0.8) * 180 / pi) + 300e3 * fasor(1, -acos(0.95) * 180 / pi) + 450e3;
  imprimir_fasor('S', s, 'VA');
  printf('IL = %.6g A\n', abs(s) / (sqrt(3) * 13.8e3));
  printf('fp = %.6g\n', real(s) / abs(s));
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
