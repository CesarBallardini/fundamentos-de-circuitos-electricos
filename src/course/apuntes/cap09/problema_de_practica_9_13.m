function problema_de_practica_9_13()
  % Problema de práctica 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 397): un atraso de 90° con dos etapas RC.
  % Figura 9.34: dos etapas de 10 Ω en serie y −j10 Ω en derivación, con la salida sobre el segundo capacitor.
  % Z = −j10 ∥ (10 − j10) es lo que ve el nodo intermedio V1; V1/Vi = Z/(10 + Z) y Vo/V1 = −j10/(10 − j10).
  % Con 10 V eficaces en la entrada, Vo = 10·|Vo/Vi| V eficaces.
  %
  % Respuesta del libro: un diseño representativo es el de la figura 9.34; 3.33 V eficaces.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  R = 10; Zc = -10j;
  Z = Zc * (R + Zc) / (Zc + R + Zc);   % 2 - j6 Ω
  H1 = Z / (R + Z);
  H2 = Zc / (R + Zc);
  imprimir_fasor('Z', Z, ' Ω');
  imprimir_fasor('V1/Vi', H1, '');
  imprimir_fasor('Vo/V1', H2, '');
  imprimir_fasor('Vo/Vi', H1 * H2, '');
  printf('Vo = %.6g V\n', 10 * abs(H1 * H2));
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
