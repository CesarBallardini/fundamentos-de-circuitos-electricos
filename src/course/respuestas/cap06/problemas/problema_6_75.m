function problema_6_75()
  % Problema 6.75 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con una rampa.
  % vo = -RC dvi/dt con RC = 2.5 s y 12 mV/s.
  vo = -250e3 * 10e-6 * 12;   % mV
  printf('vo = %.6g mV\n', vo);
end
