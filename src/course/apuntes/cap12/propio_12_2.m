function propio_12_2()
  % Ejemplo propio 12.2: el equivalente por fase de un alimentador de 13.2 kV (datos supuestos).
  % Barra de 13.2 kV, 50 Hz; línea de 8(0.30 + j0.38) Ω por fase; planta de impedancia constante, 3 MVA con fp 0.9.
  % Resultado de los apuntes: Ia = 123.74∠−27.41° A, VAN = 7186.9∠−1.57° V, S carga = 2401.2 + j1162.9 kVA.
  vl = 13200; zl = 8 * (0.30 + 0.38j);
  van = vl / sqrt(3);
  zy = fasor(vl^2 / 3e6, acosd(0.9));
  ia = van / (zl + zy);
  v_an = ia * zy;
  s_carga = 3 * v_an * conj(ia);
  s_barra = 3 * van * conj(ia);
  printf('Van = %.6g V\n', van);
  imprimir_fasor('ZY', zy, 'Ω');
  imprimir_fasor('Ia', ia, 'A');
  imprimir_fasor('VAN', v_an, 'V');
  imprimir_fasor('VAB', v_an * (1 - fasor(1, -120)), 'V');
  printf('caída relativa = %.6g\n', 1 - abs(v_an) / van);
  imprimir_fasor('S carga', s_carga / 1e3, 'kVA');
  imprimir_fasor('S barra', s_barra / 1e3, 'kVA');
  imprimir_fasor('S línea', 3 * abs(ia)^2 * zl / 1e3, 'kVA');
  printf('rendimiento = %.6g\n', real(s_carga) / real(s_barra));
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
