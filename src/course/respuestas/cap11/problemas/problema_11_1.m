function problema_11_1()
  % Problema 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia instantánea y promedio.
  % i = 20 cos(50t + 60°); p = ½VmIm[cos(θv − θi) + cos(2ωt + θv + θi)].
  Vm = 160; Im = 20;                % V, A (pico)
  theta_v = 0; theta_i = -30 + 90;  % -20 sen(50t - 30°) = 20 cos(50t + 60°)
  omega = 50;                       % rad/s
  P = 0.5 * Vm * Im * cosd(theta_v - theta_i);
  p_t = sprintf('$%.4g + %.4g\\cos(%.4gt + %.4g^\\circ)$', P, 0.5 * Vm * Im, 2 * omega, theta_v + theta_i);
  printf('p(t) = %s W\n', p_t);
  printf('P = %.6g W\n', P);
end
