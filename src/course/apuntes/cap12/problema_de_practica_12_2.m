function problema_de_practica_12_2()
  % Problema de práctica 12.2 (Alexander y Sadiku, 3.ª ed., sección 12.3, p. 512): un Y-Y con tres impedancias por fase.
  % Vab = Van - Vbn; por fase, Ia = Van/(Zs + Zl + ZL) con ZY = 25 + j20 Ω.
  % Respuesta del libro: a) 207.85∠60°, 207.85∠−60°, 207.85∠−180° V; b) 3.75∠−8.66°, 3.75∠−128.66°, 3.75∠−111.34° A (errata: 3.75∠111.34° A).
  a = fasor(1, 120);
  van = fasor(120, 30);
  zs = 0.4 + 0.3j; zl = 0.6 + 0.7j; zc = 24 + 19j;
  vab = van * (1 - a^2);
  ia = van / (zs + zl + zc);
  imprimir_fasor('Vab', vab, 'V');
  imprimir_fasor('Vbc', vab * a^2, 'V');
  imprimir_fasor('Vca', vab * a, 'V');
  imprimir_fasor('Ia', ia, 'A');
  imprimir_fasor('Ib', ia * a^2, 'A');
  imprimir_fasor('Ic', ia * a, 'A');
  imprimir_fasor('Vab en los bornes del generador', (van - ia * zs) * (1 - a^2), 'V');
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
