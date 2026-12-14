import * as TabsPrimitive from '@radix-ui/react-tabs';
import { cn } from '../../lib/utils.js';
export const Tabs = TabsPrimitive.Root;
export const TabsList = ({ className, ...props }) => <TabsPrimitive.List className={cn('inline-flex h-10 items-center justify-center gap-1 rounded-lg border border-white/10 bg-black/20 p-1', className)} {...props}/>;
export const TabsTrigger = ({ className, ...props }) => <TabsPrimitive.Trigger className={cn('inline-flex items-center justify-center rounded-md px-3 py-1.5 text-xs font-semibold text-stone-400 outline-none transition focus-visible:ring-2 focus-visible:ring-amber-300 data-[state=active]:bg-amber-200/15 data-[state=active]:text-amber-100', className)} {...props}/>;
export const TabsContent = ({ className, ...props }) => <TabsPrimitive.Content className={cn('outline-none focus-visible:ring-2 focus-visible:ring-amber-300', className)} {...props}/>;
