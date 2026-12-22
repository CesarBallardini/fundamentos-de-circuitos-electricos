function problema_de_practica_4_18()
  % Problema de práctica 4.18 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 160): un puente desequilibrado.
  % Thevenin entre t y n (figura 4.66): VTh con dos divisores, RTh = 20 ∥ 30 + 60 ∥ 40; I = VTh/(RTh + 14).
  % Respuesta del libro: 64 mA.
  v = 16;
  v_t = v * 30 / (20 + 30);
  v_n = v * 40 / (60 + 40);
  r_th = 20 * 30 / (20 + 30) + 60 * 40 / (60 + 40);
  printf('VTh = %.6g V\n', v_t - v_n);
  printf('RTh = %.6g Ω\n', r_th);
  printf('I = %.6g mA\n', (v_t - v_n) / (r_th + 14) * 1e3);
end
