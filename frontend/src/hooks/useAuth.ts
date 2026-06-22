import { useEffect } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useNavigate } from 'react-router-dom';
import { authApi } from '@/api/auth';
import { useAuthStore } from '@/store/authStore';
import type { LoginData, RegisterData, User } from '@/types';

export function useAuth() {
  const { user, isAuthenticated, isLoading, setUser, login: storeLogin, logout: storeLogout, setLoading } = useAuthStore();
  const queryClient = useQueryClient();

  const { data, isLoading: queryLoading } = useQuery({
    queryKey: ['auth', 'me'],
    queryFn: authApi.checkAuth,
    enabled: isAuthenticated,
    retry: false,
    staleTime: 5 * 60 * 1000,
  });

  useEffect(() => {
    if (data) setUser(data);
    else if (!isAuthenticated) setLoading(false);
  }, [data, isAuthenticated]);

  useEffect(() => {
    setLoading(queryLoading && isAuthenticated);
  }, [queryLoading]);

  const loginMutation = useMutation({
    mutationFn: (data: LoginData) => authApi.login(data).then(async (tokens) => {
      storeLogin(tokens.access, tokens.refresh);
      const userData = await authApi.checkAuth();
      setUser(userData);
      return userData;
    }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['auth'] });
    },
  });

  const registerMutation = useMutation({
    mutationFn: (data: RegisterData) => authApi.register(data),
  });

  const updateProfileMutation = useMutation({
    mutationFn: (data: Partial<User>) => authApi.updateProfile(data),
    onSuccess: (data) => setUser(data),
  });

  return {
    user,
    isAuthenticated,
    isLoading,
    login: loginMutation.mutateAsync,
    loginError: loginMutation.error,
    isLoginPending: loginMutation.isPending,
    register: registerMutation.mutateAsync,
    registerError: registerMutation.error,
    isRegisterPending: registerMutation.isPending,
    updateProfile: updateProfileMutation.mutateAsync,
    logout: storeLogout,
  };
}
