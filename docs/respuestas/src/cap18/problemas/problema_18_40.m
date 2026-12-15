function problema_18_40()
  % Problema 18.40 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC serie con un triángulo.
  % Triángulo de 1 V de pico en t = 1 s y 2 s de base, aplicado a un RC serie de 2 Ω y 1 F; i es la de la malla.
  % Planteo: V = (1 − e^(−jω))²/(jω)²; I = jωV/(1 + j2ω) = (1 − e^(−jω))²[1/jω − 1/(jω + ½)], y 1/jω − 1/(jω + ½) ⇔
  % g(t); cada e^(−jωk) retarda k segundos.
  g = @(t) (1 - exp(-t / 2)) .* (t > 0);   % inversa de 1/jω − 1/(jω + ½)
  i = @(t) g(t) - 2 * g(t - 1) + g(t - 2);
  printf('i(t) = %s A\n', '$g(t) - 2g(t - 1) + g(t - 2)$, con $g(t) = (1 - e^{-t/2})u(t)$');
  printf('i(1 s) = %.6g A\n', i(1));
end
