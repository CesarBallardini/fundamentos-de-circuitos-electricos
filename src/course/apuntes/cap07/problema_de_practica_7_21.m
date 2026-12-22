function problema_de_practica_7_21()
  % Problema de práctica 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 298): el retardo de un relevador.
  % Bobina de 200 Ω y 500 mH conectada a 110 V; los contactos cierran con 350 mA.
  % Respuesta del libro: 2.529 ms.
  R = 200; L = 0.5; V = 110; umbral = 0.35;
  i_inf = V / R;
  tau = L / R;
  td = tau * log(i_inf / (i_inf - umbral));
  printf('i(∞) = %.6g mA\n', i_inf * 1e3);
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('td = %.6g ms\n', td * 1e3);
end
