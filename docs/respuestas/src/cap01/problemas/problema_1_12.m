function problema_1_12()
  % Problema 1.12 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga acumulada con una corriente por tramos.
  % q(t) = ∫ i dτ entre 0 y t, tramo por tramo, sumando la carga al final de cada tramo anterior.
  q6 = 3 * 6^2 / 2;               % ∫ 3t dt entre 0 y 6 s, C
  q10 = q6 + 18 * (10 - 6);       % C
  q15 = q10 - 12 * (15 - 10);     % C
  q_t = sprintf('$1.5t^2$ C en 0–6 s, $%g+18(t-6)$ C en 6–10 s, $%g-12(t-10)$ C en 10–15 s, %g C en 15–20 s', ...
                q6, q10, q15);
  printf('q(t) = %s\n', q_t);
  printf('q(6 s) = %.6g C\n', q6);
  printf('q(10 s) = %.6g C\n', q10);
  printf('q(15 s) = %.6g C\n', q15);
end
