function problema_12_80()
  % Problema 12.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): la carga desconocida de tres.
  % S2 = Stotal - S1 - S3; fp2 = P2/|S2|.
  s_total = sqrt(3) * 208 * 84.6 * fasor(1, acos(0.8) * 180 / pi);
  s1 = 6e3 * fasor(1, acos(0.83) * 180 / pi);
  s3 = 8e3 / 0.7071 * fasor(1, -acos(0.7071) * 180 / pi);
  s2 = s_total - s1 - s3;
  imprimir_fasor('S2', s2, 'VA');
  printf('|S2| = %.6g VA\n', abs(s2));
  printf('fp2 = %.6g\n', real(s2) / abs(s2));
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
