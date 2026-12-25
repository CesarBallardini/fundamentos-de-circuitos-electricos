function problema_de_practica_12_6()
  % Problema de práctica 12.6 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 523): potencias del Y-Y del 12.2.
  % S fuente = −3 Van Ia* (absorbida); S = 3|Ia|² Z en la carga, la impedancia interna y la línea.
  % Respuesta del libro: fuente −(1054 + j843.3) VA, carga 1012 + j801.6 VA (con Ia = 3.75 A).
  van = fasor(120, 30);
  zs = 0.4 + 0.3j; zl = 0.6 + 0.7j; zc = 24 + 19j;
  ia = van / (zs + zl + zc);
  i2 = abs(ia)^2;
  s = [-3 * van * conj(ia), 3 * i2 * zc, 3 * i2 * zs, 3 * i2 * zl];
  imprimir_fasor('S fuente', s(1), 'VA');
  imprimir_fasor('S carga', s(2), 'VA');
  imprimir_fasor('S impedancia interna', s(3), 'VA');
  imprimir_fasor('S línea', s(4), 'VA');
  printf('suma de potencias absorbidas = %.6g%+.6gj VA\n', round([real(sum(s)), imag(sum(s))] * 1e9) / 1e9 + 0);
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
