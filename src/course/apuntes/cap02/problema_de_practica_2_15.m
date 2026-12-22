function problema_de_practica_2_15()
  % Problema de práctica 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 58): un puente con una delta.
  % Figura 2.54: delta p-m-q (24, 10, 20 Ω) a estrella; Rab = 13 + Rp + (Rm + 30) || (Rq + 50); i = 100/Rab.
  % Respuesta del libro: Rab = 40 Ω, i = 2.5 A.
  paralelo = @(r) 1 / sum(1 ./ r);
  r_pm = 24; r_pq = 10; r_mq = 20;   % Ω
  suma = r_pm + r_pq + r_mq;
  r_p = r_pm * r_pq / suma;
  r_m = r_pm * r_mq / suma;
  r_q = r_pq * r_mq / suma;
  rab = 13 + r_p + paralelo([r_m + 30, r_q + 50]);
  printf('Rab = %.6g Ω\n', rab);
  printf('i = %.6g A\n', 100 / rab);
end
