function ejemplo_12_6()
  % Ejemplo 12.6 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 522): potencias de la fuente, la línea y la carga.
  % Por fase: Ia = Van/(Zl + Z); S fuente = -3 Van conj(Ia), S carga = 3|Ia|^2 Z, S línea = 3|Ia|^2 Zl.
  % Respuesta del libro: Ss = −(2087 + j834.6) VA, SL = 1392 + j1113 VA, Sℓ = 695.6 − j278.3 VA; Ss + Sℓ + SL = 0.
  z_l = 5 - 2j; z_c = 10 + 8j;
  van = fasor(110, 0);
  ia = van / (z_l + z_c);
  s_fuente = -3 * van * conj(ia);             % absorbida por la fuente
  s_carga = 3 * abs(ia)^2 * z_c;
  s_linea = 3 * abs(ia)^2 * z_l;
  suma = round(abs(s_fuente + s_carga + s_linea) * 1e9) / 1e9 + 0;   % cero salvo el redondeo
  imprimir_fasor('S fuente', s_fuente, 'VA');
  imprimir_fasor('S carga', s_carga, 'VA');
  imprimir_fasor('S línea', s_linea, 'VA');
  printf('suma de potencias absorbidas = %.6g VA\n', suma);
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
