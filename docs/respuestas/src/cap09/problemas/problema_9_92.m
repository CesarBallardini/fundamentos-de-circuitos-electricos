function problema_9_92()
  % Problema 9.92 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): impedancia característica de una línea.
  % Raíz principal: raíz del módulo y mitad del ángulo.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Z = fasor(100, 75); Y = fasor(450e-6, 48);
  imprimir_fasor('a) Zo', sqrt(Z / Y), ' Ω');
  imprimir_fasor('b) γ', sqrt(Z * Y), '');
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
